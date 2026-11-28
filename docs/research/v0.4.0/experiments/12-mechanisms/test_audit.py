import json, os, shutil, tempfile, unittest
from pathlib import Path
from audit import audit

@unittest.skipUnless(os.environ.get('PDAC_MECHANISM_EVIDENCE'),'set PDAC_MECHANISM_EVIDENCE to the extracted public evidence directory')
class AuditNegatives(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        source=Path(os.environ['PDAC_MECHANISM_EVIDENCE'])
        for name in ['mechanism-run-final','governance-run-2']:shutil.copytree(source/name,self.root/name,ignore=shutil.ignore_patterns('workspace'))
        self.m=self.root/'mechanism-run-final';self.g=self.root/'governance-run-2'
    def test_positive(self):self.assertEqual(audit(self.m,self.g)['actual_applies'],3)
    def test_missing_receipt(self):
        (self.m/'logs/baseline-preservation-z3.json').unlink()
        with self.assertRaises(AssertionError):audit(self.m,self.g)
    def test_fabricated_status(self):
        path=self.m/'result.json';value=json.loads(path.read_text());value['probes'][0]['observed']['z3']['statuses']=['sat'];path.write_text(json.dumps(value))
        with self.assertRaises(AssertionError):audit(self.m,self.g)
    def test_approval_pin_tamper(self):
        path=self.g/'result.json';value=json.loads(path.read_text());value['approvals'][0]['authority_sha256']='0'*64;path.write_text(json.dumps(value))
        with self.assertRaises(AssertionError):audit(self.m,self.g)
if __name__=='__main__':unittest.main()
