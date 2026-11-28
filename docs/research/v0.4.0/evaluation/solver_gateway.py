"""Per-author socket gateway: pinned solvers, host-owned budget/receipts, no paths from clients."""
import hashlib, json, re, socketserver, sys, threading, tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'experiments'))
from run import run
from isolation import namespace

SOLVER_LOCK=threading.Lock()

class Gateway:
    def __init__(self,path,tools,logs,calls=64,queries=2048,work=None,package=None):
        self.logs=Path(logs);self.logs.mkdir(parents=True);self.tools=tools;self.calls=0;self.queries=0;self.maxcalls=calls;self.maxqueries=queries;self.lock=threading.Lock();self.closing=threading.Event()
        outer=self;self.work=work;self.package=package
        class Handler(socketserver.StreamRequestHandler):
            def handle(self):
                try:
                    self.request.settimeout(10)
                    data=self.rfile.readline(262145)
                    if len(data)>262144:raise ValueError('model exceeds 256 KiB')
                    req=json.loads(data)
                    if outer.package:
                        assert set(req)=={'args'} and isinstance(req['args'],list) and all(isinstance(x,str) for x in req['args'])
                        assert '--serialization-version' not in req['args']
                        n=0
                    else:
                        assert set(req)=={'engine','model'} and req['engine'] in outer.tools and isinstance(req['model'],str)
                        text=re.sub(r'"(?:[^\"]|\"\")*"|;[^\n]*','',req['model'])
                        n=len(re.findall(r'\(\s*check-sat(?:-assuming)?\b',text))
                    with outer.lock:
                        if outer.closing.is_set() or outer.calls>=outer.maxcalls or outer.queries+n>outer.maxqueries:raise ValueError('predeclared author solver budget exhausted')
                        outer.calls+=1;outer.queries+=n;label=f'query-{outer.calls:03d}';model=outer.logs/(label+'.smt2')
                        if not outer.package:model.write_text(req['model'])
                        (outer.logs/'budget.json').write_text(json.dumps({'processes_reserved':outer.calls,'queries_reserved':outer.queries,'max_processes':calls,'max_queries':queries}))
                    with SOLVER_LOCK:
                        if outer.closing.is_set():raise ValueError('author session ended; queued job cancelled')
                        if outer.package:
                            cmd=['node','/tools/productshape/node_modules/@prodshape/cli/dist/bin.js','--serialization-version','v1alpha2',*req['args']]
                            wrapped=namespace(outer.work,cmd,tools={'productshape':outer.package},network=False)
                            result=run(label,wrapped,outer.logs,cwd=outer.logs)
                        else:
                            cmd=['/tools/solver','/tools/input.smt2']
                            if req['engine']=='cvc5':cmd[1:1]=['--lang=smt2','--incremental']
                            with tempfile.TemporaryDirectory(prefix='pdac-solver-scratch-') as scratch:
                                wrapped=namespace(scratch,cmd,tools={'solver':outer.tools[req['engine']],'input.smt2':model},network=False)
                                result=run(label,wrapped,outer.logs,cwd=outer.logs)
                    receipt=json.loads((outer.logs/(label+'.json')).read_text());receipt['gateway_request']=req if outer.package else {'engine':req['engine'],'model_sha256':hashlib.sha256(model.read_bytes()).hexdigest()}
                    if not outer.package:
                        receipt['gateway_model_sha256']=hashlib.sha256(model.read_bytes()).hexdigest();receipt['gateway_solver_sha256']=hashlib.sha256(Path(outer.tools[req['engine']]).read_bytes()).hexdigest()
                    (outer.logs/(label+'.json')).write_text(json.dumps(receipt,indent=2)+'\n')
                    answer={'returncode':result.returncode,'stdout':result.stdout.decode(errors='replace'),'stderr':result.stderr.decode(errors='replace')}
                except Exception as error:answer={'returncode':125,'stdout':'','stderr':str(error)}
                self.wfile.write(json.dumps(answer).encode()+b'\n')
        class Server(socketserver.ThreadingUnixStreamServer):
            daemon_threads=False
            block_on_close=True
        self.server=Server(str(path),Handler);self.thread=threading.Thread(target=self.server.serve_forever,daemon=True)
    def __enter__(self):self.thread.start();return self
    def __exit__(self,*args):self.closing.set();self.server.shutdown();self.server.server_close();self.thread.join()


class PipeGateway(Gateway):
    """Same audited backend/budget; FIFO requests and read-only replies need no network escape."""
    def __init__(self,path,*args,**kwargs):
        super().__init__(path,*args,**kwargs)
        import os
        self.socket_path=Path(path);self.request_path=Path(str(path)+'.request')
        self.reply_path=Path(str(path)+'.replies');self.reply_path.mkdir(mode=0o700)
        os.mkfifo(self.request_path,0o600)
        self.pipe_fd=os.open(self.request_path,os.O_RDWR|os.O_NONBLOCK)
        self.request_path.chmod(0o200)
        self.pipe_thread=threading.Thread(target=self.relay,daemon=True)
        self.active_lock=threading.Lock();self.active_channel=None;self.closed=False
        self.transport={'lines':0,'forwarded':0,'rejected':0}
    def mounts(self,name):return {name+'.request':self.request_path,name+'.replies':self.reply_path}
    def __enter__(self):
        super().__enter__();self.pipe_thread.start();return self
    def relay(self):
        import os,select,socket
        pending=b'';seen=set();lines=0
        while not self.closing.is_set():
            if not select.select([self.pipe_fd],[],[],.05)[0]:continue
            pending+=os.read(self.pipe_fd,65536)
            if len(pending)>524288:
                self.closing.set();break
            while b'\n' in pending and not self.closing.is_set():
                line,pending=pending.split(b'\n',1);lines+=1;self.transport['lines']=lines
                if lines>self.maxcalls:
                    self.closing.set();break
                try:
                    envelope=json.loads(line)
                    assert set(envelope)=={'nonce','payload'}
                    nonce=envelope['nonce'];assert isinstance(nonce,str) and re.fullmatch('[a-f0-9]{32}',nonce) and nonce not in seen
                    seen.add(nonce)
                    payload=json.dumps(envelope['payload']).encode()+b'\n';assert len(payload)<=262144
                    with socket.socket(socket.AF_UNIX) as channel:
                        channel.settimeout(480)
                        with self.active_lock:
                            if self.closing.is_set():break
                            self.active_channel=channel
                        channel.connect(str(self.socket_path));channel.sendall(payload)
                        response=channel.makefile('rb').readline(8*1024*1024+1)
                        with self.active_lock:self.active_channel=None
                        self.transport['forwarded']+=1
                    assert len(response)<=8*1024*1024
                    json.loads(response)
                    temporary=self.reply_path/(nonce+'.tmp')
                    with temporary.open('xb') as f:f.write(response)
                    temporary.chmod(0o400);temporary.rename(self.reply_path/(nonce+'.json'))
                except (AssertionError,ValueError,OSError,TypeError,RecursionError):
                    self.transport['rejected']+=1
                    # Malformed/duplicate requests never reach another path or restart computation.
                    continue
    def __exit__(self,*args):
        if self.closed:return
        self.closed=True;self.closing.set()
        import os,socket
        with self.active_lock:
            if self.active_channel is not None:
                try:self.active_channel.shutdown(socket.SHUT_RDWR)
                except OSError:pass
        try:
            if self.pipe_thread.ident is not None:self.pipe_thread.join(timeout=2)
        finally:
            try:
                if self.thread.is_alive():super().__exit__(*args)
                else:self.server.server_close()
            finally:
                os.close(self.pipe_fd)
                (self.logs/'transport.json').write_text(json.dumps(self.transport,indent=2)+'\n')
        assert not self.pipe_thread.is_alive(),'pipe relay cleanup did not finish'

_PIPE_CLIENT=r'''import fcntl,json,os,sys,time,uuid
from pathlib import Path
nonce=uuid.uuid4().hex
fd=os.open('/tools/'+channel+'.request',os.O_WRONLY)
with os.fdopen(fd,'wb',buffering=0) as request:
    fcntl.flock(request,fcntl.LOCK_EX)
    data=json.dumps({'nonce':nonce,'payload':payload}).encode()+b'\n'
    while data:
        written=request.write(data)
        if not written:raise SystemExit('request channel closed; no retry')
        data=data[written:]
reply=Path('/tools/'+channel+'.replies')/(nonce+'.json')
deadline=time.monotonic()+480
while not reply.is_file():
    if time.monotonic()>deadline:raise SystemExit('bounded reply wait exhausted; no request retry')
    time.sleep(.05)
r=json.loads(reply.read_bytes());sys.stdout.write(r['stdout']);sys.stderr.write(r['stderr']);raise SystemExit(r['returncode'])
'''
CLIENT='''#!/usr/bin/env python3
import sys
from pathlib import Path
if len(sys.argv)!=2:raise SystemExit('Use z3/cvc5 FILE.smt2; no retry loop')
channel='solver'
payload={'engine':Path(sys.argv[0]).name,'model':Path(sys.argv[1]).read_text()}
'''+_PIPE_CLIENT
PRODUCTSHAPE_CLIENT='''#!/usr/bin/env python3
import sys
channel='productshape'
payload={'args':sys.argv[1:]}
'''+_PIPE_CLIENT
