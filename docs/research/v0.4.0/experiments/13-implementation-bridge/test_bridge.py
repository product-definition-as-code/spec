import json,os,shutil,tempfile,unittest
from pathlib import Path
from runtime_check import expected,valid
from audit import audit

class PolicyBoundary(unittest.TestCase):
    def test_lead_and_domain_distinguish_old_bindings(self):
        self.assertNotEqual(expected(2,0,0,31,7,0,1,60),expected(2,0,0,31,7,0,1,30))
        self.assertNotEqual(expected(2,0,0,0,7,0,1,30),expected(2,0,0,0,7,0,2,30))
    def test_current_preconditions_and_terminal_release(self):
        self.assertFalse(valid(2,1,1,2))
        self.assertTrue(valid(2,2,1,2))
        self.assertEqual(expected(2,0,2,0,7,2,2,30),[False,0,2,7])

@unittest.skipUnless(os.environ.get('PDAC_BRIDGE_EVIDENCE'),'set PDAC_BRIDGE_EVIDENCE to a retained/extracted qualified run')
class Evidence(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)/'run'
        shutil.copytree(os.environ['PDAC_BRIDGE_EVIDENCE'],self.root,ignore=shutil.ignore_patterns('workspace','__pycache__'))
    def test_positive(self):self.assertEqual(audit(self.root)['actual_product_applies'],3)
    def test_missing_verification_receipt(self):
        (self.root/'logs/domain-bridge-verify.json').unlink()
        with self.assertRaises(AssertionError):audit(self.root)
    def test_generated_code_tamper(self):
        p=self.root/'implementation/domain-bridge/booking-py/module_.py';p.write_text(p.read_text()+'\n# changed\n')
        with self.assertRaises(AssertionError):audit(self.root)
    def test_fabricated_negative_outcome(self):
        p=self.root/'run-manifest.json';m=json.loads(p.read_text());m['negative_controls']['old_rule_runtime_mismatches']=0;p.write_text(json.dumps(m))
        with self.assertRaises(AssertionError):audit(self.root)
    def test_out_of_precondition_observation_rejected(self):
        p=self.root/'implementation/old-after-domain-runtime.json';m=json.loads(p.read_text());m['cases'][0]['input'][1]=-1;p.write_text(json.dumps(m))
        with self.assertRaises(AssertionError):audit(self.root)

if __name__=='__main__':unittest.main()
