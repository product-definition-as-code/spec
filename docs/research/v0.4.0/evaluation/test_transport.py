import json,os,subprocess,tempfile,threading,time,unittest
from pathlib import Path
from unittest.mock import patch,MagicMock
from solver_gateway import PipeGateway
import pilot

class TransportFailureHandling(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name)
    def request(self,g,nonce='a'*32):
        fd=os.open(g.request_path,os.O_WRONLY)
        os.write(fd,(json.dumps({'nonce':nonce,'payload':{'engine':'z3','model':'(check-sat)'}})+'\n').encode());os.close(fd)
    def fake_run(self,name,command,output,cwd):
        (output/(name+'.json')).write_text('{}')
        return subprocess.CompletedProcess(command,0,b'sat\n',b'')
    def test_malformed_and_deep_inputs_do_not_kill_relay_or_execute(self):
        tool=self.root/'solver';tool.write_bytes(b'fixture')
        with patch('solver_gateway.run',side_effect=self.fake_run) as run:
            with PipeGateway(self.root/'s',{'z3':str(tool)},self.root/'logs') as g:
                fd=os.open(g.request_path,os.O_WRONLY)
                os.write(fd,b'1\n'+b'['*2000+b']'*2000+b'\n');os.close(fd)
                self.request(g)
                deadline=time.monotonic()+2
                while not (g.reply_path/('a'*32+'.json')).exists() and time.monotonic()<deadline:time.sleep(.01)
                self.assertTrue((g.reply_path/('a'*32+'.json')).is_file())
                self.assertTrue(g.pipe_thread.is_alive())
            self.assertEqual(run.call_count,1)
        record=json.loads((self.root/'logs/transport.json').read_text());self.assertEqual(record['rejected'],2)
    def test_shutdown_interrupts_pending_reply_and_still_closes_backend(self):
        entered=threading.Event();release=threading.Event();tool=self.root/'solver';tool.write_bytes(b'fixture')
        def slow(*args,**kwargs):entered.set();release.wait(2);return self.fake_run(*args,**kwargs)
        with patch('solver_gateway.run',side_effect=slow):
            g=PipeGateway(self.root/'s',{'z3':str(tool)},self.root/'logs');g.__enter__();self.request(g)
            self.assertTrue(entered.wait(2));closer=threading.Thread(target=g.__exit__);closer.start()
            deadline=time.monotonic()+1
            while g.pipe_thread.is_alive() and time.monotonic()<deadline:time.sleep(.01)
            self.assertFalse(g.pipe_thread.is_alive());release.set();closer.join(3)
            self.assertFalse(closer.is_alive());self.assertFalse(g.thread.is_alive());g.__exit__()
    def run_author_failure(self,gateway):
        out=self.root/'trial';out.mkdir()
        def packet(work,*args):work.mkdir();return {}
        def copy(source,target):Path(target).write_text('PUBLIC_AUTH_FIXTURE')
        f={'tools':{'z3':{'path':'/unused'}},'model_requested':'fixture'}
        job={'id':'public','cohort':3,'seed':'public','episode':'PUBLIC','episode_index':0}
        with patch('pilot.packet',side_effect=packet),patch('pilot.shutil.copyfile',side_effect=copy),patch('pilot.Gateway',gateway),patch('pilot.git',return_value='public-fixture'),patch('pilot.subprocess.run',return_value=subprocess.CompletedProcess([],0,b'PUBLIC_EVENT',b'')):
            pilot.author(out,f,job)
        target=out/'attempts/public';self.assertFalse((target/'auth/auth.json').exists());self.assertTrue((target/'events.jsonl').exists())
        return json.loads((target/'receipt.json').read_text())
    def test_setup_failure_preserves_receipt_and_removes_auth(self):
        gateway=MagicMock(side_effect=RuntimeError('public setup failure'));r=self.run_author_failure(gateway)
        self.assertEqual(r['returncode'],127);self.assertNotEqual(r['status'],'completed')
    def test_cleanup_failure_preserves_events_and_removes_auth(self):
        gateway=MagicMock();gateway.return_value.mounts.return_value={};gateway.return_value.__exit__.side_effect=RuntimeError('public close failure')
        r=self.run_author_failure(gateway);self.assertTrue(r['cleanup_defects']);self.assertEqual(r['status'],'failed cleanup; no automatic retry')

if __name__=='__main__':unittest.main()
