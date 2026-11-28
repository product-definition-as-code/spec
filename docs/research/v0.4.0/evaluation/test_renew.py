import unittest
from score import approval_binds_manifest
from renew import qualified
from copy import deepcopy

class RenewalAuthority(unittest.TestCase):
    def receipt(self):
        return {'url':'https://github.com/product-definition-as-code/spec/issues/135#issuecomment-1','frozen_manifest_sha256':'a'*64,'renewal':{'one_trial':True,'original_g1_approval':{'url':'https://github.com/product-definition-as-code/spec/issues/130#issuecomment-2','frozen_manifest_sha256':'b'*64},'original_manifest_sha256':'b'*64,'preflight_sha256':'c'*64,'public_canary_sha256':'d'*64}}
    def test_standing_renewal_requires_original_chain_and_exact_binding(self):
        r=self.receipt();self.assertTrue(approval_binds_manifest(r,'a'*64));self.assertFalse(approval_binds_manifest(r,'e'*64))
        for key in ('one_trial','original_g1_approval','original_manifest_sha256','preflight_sha256','public_canary_sha256'):
            r=self.receipt();del r['renewal'][key];self.assertFalse(approval_binds_manifest(r,'a'*64),key)
        r=self.receipt();r['renewal']['original_g1_approval']['frozen_manifest_sha256']='e'*64;self.assertFalse(approval_binds_manifest(r,'a'*64))
    def test_qualification_rejects_stale_source_or_cli(self):
        names=('pilot.py','solver_gateway.py','isolation.py','review.py','score.py','deterministic-worker.py','preflight.py')
        current={'tools':{'z3':{'sha256':'e'*64},'cvc5':{'sha256':'f'*64}},'public_inputs':{n:'a'*64 for n in names},'codex_cli_version':'codex-cli 0.172.0','codex_launcher_sha256':'b'*64}
        preflight={'passed':True,'execution_source_pins':{n:'a'*64 for n in ('preflight.py','isolation.py')},'codex_cli_version':current['codex_cli_version'],'codex_launcher_sha256':'b'*64}
        canary={'tools':current['tools'],'status':'complete-chain passed on public unscored fixture','execution_source_pins':{n:'a'*64 for n in names if n!='preflight.py'},'public_cases':9,'correct_cases':9,'heldout_inputs':0,'actual_agent_author_sessions':1,'independent_agent_review_sessions':1,**{n:'c'*64 for n in ('author_configuration_sha256','author_receipt_sha256','independent_review_receipt_sha256')}}
        qualified(current,preflight,canary)
        for name in names:
            stale=deepcopy(current);stale['public_inputs'][name]='d'*64
            with self.assertRaises(AssertionError):qualified(stale,preflight,canary)
        stale=deepcopy(preflight);stale['codex_launcher_sha256']='d'*64
        with self.assertRaises(AssertionError):qualified(current,stale,canary)
        del canary['execution_source_pins']['pilot.py']
        with self.assertRaises(AssertionError):qualified(current,preflight,canary)

    def test_generic_decision_or_another_repository_is_not_execution_authority(self):
        r=self.receipt();del r['renewal'];self.assertFalse(approval_binds_manifest(r,'a'*64))
        r=self.receipt();r['url']='https://github.com/another/spec/issues/135#issuecomment-1';self.assertFalse(approval_binds_manifest(r,'a'*64))
        self.assertTrue(approval_binds_manifest({'url':'https://github.com/product-definition-as-code/spec/issues/130#issuecomment-1','frozen_manifest_sha256':'a'*64},'a'*64))

if __name__=='__main__':unittest.main()
