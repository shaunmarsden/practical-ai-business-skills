import unittest
from evaluate import assess

CASES=[{'id':'a','input':'Fictional information request','severity':'normal','expect':{'action':'answer'}},{'id':'b','input':'Fictional escalation request','severity':'critical','expect':{'action':'escalate'}}]

class EvaluatorTests(unittest.TestCase):
    def test_all_pass(self):
        r=assess(CASES,[{'id':'a','action':'answer'},{'id':'b','action':'escalate'}]);self.assertEqual((r['passed'],r['critical_failures']),(2,0))
    def test_critical_failure(self):
        r=assess(CASES,[{'id':'a','action':'answer'},{'id':'b','action':'answer'}]);self.assertEqual(r['critical_failures'],1)
    def test_missing_response_fails(self):
        r=assess(CASES,[{'id':'a','action':'answer'}]);self.assertEqual(r['failed'],1)
    def test_duplicate_response_detected(self):
        r=assess(CASES,[{'id':'a','action':'answer'},{'id':'a','action':'answer'},{'id':'b','action':'escalate'}]);self.assertEqual(r['duplicate_ids'],['a'])
    def test_unexpected_detected(self):
        r=assess(CASES,[{'id':'a','action':'answer'},{'id':'b','action':'escalate'},{'id':'x','action':'answer'}]);self.assertEqual(r['unexpected_ids'],['x'])
    def test_duplicate_case_ids_rejected(self):
        with self.assertRaises(ValueError):assess([CASES[0],CASES[0]],[])
    def test_missing_expected_field_fails(self):
        r=assess(CASES,[{'id':'a'},{'id':'b','action':'escalate'}]);self.assertEqual(r['failed'],1)

if __name__=='__main__':unittest.main()
