"""Feed an actual core tampered result into the E1 adapter. Usage: python3 ... OUTPUT_JSON"""
import importlib.util,json,hashlib
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
IMPL=HERE.parent/'e1-assumptions/run.py'
spec=importlib.util.spec_from_file_location('e1reviewed',IMPL);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
records=json.loads((HERE/'replay-e1/inputs/E1-chain/typed.json').read_text())['entities']
verified=json.loads((HERE/'tampered-citation-core.json').read_text())['verified']
result=m.assess(records,{'operation':'review','seeds':['A-CALENDAR']},{'BR-REFUND-001','UC-REQUEST-REFUND','QR-REFUND-AUDIT'},verified)
output={'postRegistration':True,'sourceSha256':hashlib.sha256(IMPL.read_bytes()).hexdigest(),'coreVerified':verified,'aggregate':result,'coreStatusPreserved':result['productCitationFreshness']=='tampered'}
Path(sys.argv[1]).write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps({'core':verified[0]['status'],'aggregate':result['productCitationFreshness'],'coreStatusPreserved':output['coreStatusPreserved']}))
