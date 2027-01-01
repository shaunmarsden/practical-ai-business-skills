import unittest
from create_cases import build
from report import render

class ProductTests(unittest.TestCase):
    def test_create_preserves_expectations(self):
        x=build({'task':'test','scenarios':[{'input':'a','severity':'normal','expect':{'action':'ok'}}]})
        self.assertEqual(x[0]['expect'],{'action':'ok'})
        self.assertEqual(x[0]['id'],'C001')
    def test_missing_expected_result_rejected(self):
        with self.assertRaises(ValueError):build({'task':'test','scenarios':[{'input':'a','severity':'normal'}]})
    def test_critical_requires_reason(self):
        with self.assertRaises(ValueError):build({'task':'test','scenarios':[{'input':'a','severity':'critical','expect':{'action':'escalate'}}]})
    def test_readable_report(self):
        content=render({'total':1,'passed':0,'failed':1,'critical_failures':1,'findings':[{'id':'A','severity':'critical','passed':False,'errors':['missing response']}]})
        self.assertIn('missing response',content)
        self.assertIn('Human review',content)
if __name__=='__main__':unittest.main()
