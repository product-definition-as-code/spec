import copy, tempfile, unittest
from pathlib import Path
from mechanisms import NODES,BINDINGS,ROOTS,edges,closure,key,validate,render,dependencies

class Mechanisms(unittest.TestCase):
    def test_source_binding_omission_is_not_proved_complete(self):
        with tempfile.TemporaryDirectory() as d:
            result=dependencies(Path(d),{'z3':'pinned','cvc5':'pinned'})
        self.assertTrue(result['missing_source_mapping_survives_all_formal_closures'])
        self.assertTrue(result['changes'][0]['complete_closure_invalidates'])
        self.assertTrue(result['changes'][0]['omitted_lead_edge_invalidates'])
        self.assertFalse(result['changes'][2]['complete_closure_invalidates'])
        self.assertTrue(result['changes'][3]['complete_closure_invalidates'])
    def test_reordered_associations_preserve_payload(self):
        self.assertEqual(render(NODES),render(dict(reversed(list(NODES.items())))))
    def test_missing_obligation_and_dependency_rejected(self):
        with self.assertRaises(AssertionError):validate({n:t for n,t in NODES.items() if n!='framecheck'},edges(NODES),BINDINGS,ROOTS)
        wrong=edges(NODES);wrong['guard'].remove('lead')
        with self.assertRaises(AssertionError):validate(NODES,wrong,BINDINGS,ROOTS)
    def test_recursive_and_unsupported_syntax_rejected(self):
        with self.assertRaises(AssertionError):render({'a':'(define-fun a () Bool b)','b':'(define-fun b () Bool a)'})
        with self.assertRaises(AssertionError):edges({'a':'(define-fun a () Bool true) ; comment'})

if __name__=='__main__':unittest.main()
