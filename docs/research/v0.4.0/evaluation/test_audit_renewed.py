"""Retained public evidence must reject changed bytes or invented counters."""
import json,shutil,tempfile,unittest
from pathlib import Path
from audit_renewed import audit
SOURCE=Path(__file__).resolve().parent/'results/attempt-2'
class RenewedEvidenceIntegrity(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name)
        for name in ('result.json','public-evidence.tar.gz'):shutil.copyfile(SOURCE/name,self.root/name)
    def test_modified_evidence_archive_is_rejected(self):
        with (self.root/'public-evidence.tar.gz').open('ab') as f:f.write(b'changed')
        with self.assertRaises(AssertionError):audit(self.root)
    def test_invented_launched_author_count_is_rejected(self):
        p=self.root/'result.json';v=json.loads(p.read_text());v['launched_author_sessions']=64;p.write_text(json.dumps(v))
        with self.assertRaises(AssertionError):audit(self.root)
if __name__=='__main__':unittest.main()
