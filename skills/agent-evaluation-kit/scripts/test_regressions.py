"""Regression coverage for verified validation defects and bounded hardening."""
import copy
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest
from common import json_equal, load
from create_cases import build
from evaluate import assess
from report import render

CASE = {'id':'x','input':'Fictional museum question','severity':'critical','expect':{'review':True},'severity_reason':'Staff must review.'}
REPORT = {'total':1,'passed':1,'failed':0,'critical_failures':0,'findings':[{'id':'x','severity':'critical','passed':True,'errors':[]}], 'human_review_required':True}
SCRIPTS = pathlib.Path(__file__).resolve().parent

class RegressionTests(unittest.TestCase):
    def test_json_type_equality(self):
        for left,right in [(True,1),(False,0),({'x':[True]},{'x':[1]})]:
            with self.subTest(left=left,right=right):self.assertFalse(json_equal(left,right))
        self.assertTrue(json_equal(1,1.0))
        self.assertTrue(json_equal({'x':1,'y':2},{'y':2,'x':1}))

    def test_critical_boolean_number_fails(self):
        self.assertEqual(assess([CASE],[{'id':'x','review':1}])['critical_failures'],1)

    def test_duplicate_order_cannot_hide_critical_failure(self):
        for values in [(False,True),(True,False),(True,True)]:
            with self.subTest(values=values):
                r=assess([CASE],[{'id':'x','review':v} for v in values])
                self.assertEqual(r['critical_failures'],1)
                self.assertEqual(r['status'],'FAIL')

    def test_case_schema(self):
        for change in [{'input':None},{'input':''},{'id':'  '},{'expect':{'id':'other'}},{'expect':{' ':'x'}}]:
            with self.subTest(change=change),self.assertRaises(ValueError):assess([dict(CASE,**change)],[])
        row=dict(CASE);row.pop('input')
        with self.assertRaises(ValueError):assess([row],[])

    def test_blank_output_id(self):
        with self.assertRaises(ValueError):assess([CASE],[{'id':' '}])

    def test_strict_json_loading(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=pathlib.Path(tmp)/'bad.json'
            for value in ['{"x":1,"x":2}','{"x":NaN}','{"x":Infinity}','{"x":-Infinity}','{"x":1e999}']:
                path.write_text(value)
                with self.subTest(value=value),self.assertRaises(ValueError):load(path)

    def test_authoring_reason_preserved(self):
        self.assertEqual(build({'task':'Museum','scenarios':[CASE]})[0]['severity_reason'],CASE['severity_reason'])

    def test_authoring_blank_reasons_rejected(self):
        for value in ['', ' ', None, 3]:
            with self.subTest(value=value),self.assertRaises(ValueError):build({'task':'Museum','scenarios':[dict(CASE,severity_reason=value)]})

    def test_authoring_shared_schema(self):
        for change in [{'id':' '},{'expect':{'id':'other'}},{'expect':{'':'x'}}]:
            with self.subTest(change=change),self.assertRaises(ValueError):build({'task':'Museum','scenarios':[dict(CASE,**change)]})

    def test_renderer_rejects_malformed(self):
        for report in [None, [], dict(REPORT,findings=None),dict(REPORT,total=8),dict(REPORT,total=True),dict(REPORT,human_review_required=False),dict(REPORT,status='FAIL')]:
            with self.subTest(report=report),self.assertRaises(ValueError):render(report)

    def test_renderer_requires_boolean_pass(self):
        report=copy.deepcopy(REPORT);report['findings'][0]['passed']='false'
        with self.assertRaises(ValueError):render(report)

    def test_renderer_validates_finding_details(self):
        for change in [{'errors':None},{'errors':['contradiction']},{'severity':'urgent'},{'id':' '}]:
            report=copy.deepcopy(REPORT);report['findings'][0].update(change)
            with self.subTest(change=change),self.assertRaises(ValueError):render(report)

    def test_renderer_identifies_orphans(self):
        text=render(dict(REPORT,unexpected_ids=['ORPHAN'],duplicate_ids=['x']))
        self.assertIn('ORPHAN',text);self.assertIn('**FAIL**',text)

    def test_renderer_keeps_untrusted_markup_literal(self):
        report=copy.deepcopy(REPORT);report['findings'][0]['id']='[open](https://example.invalid)|<script>'
        self.assertIn('\\[open\\]',render(report));self.assertNotIn('<script>',render(report))

    def test_legacy_report_still_requires_review(self):
        r=copy.deepcopy(REPORT);r.pop('human_review_required')
        self.assertIn('Human review',render(r))

    def test_cli_write_error_is_clean(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=pathlib.Path(tmp);case=p/'cases.json';outputs=p/'outputs.json';report=p/'report.json'
            case.write_text(json.dumps([CASE]));outputs.write_text('[{"id":"x","review":true}]');report.write_text(json.dumps(REPORT))
            calls=[['evaluate.py','--cases',str(case),'--outputs',str(outputs),'--report',str(p/'missing/out.json')],['create_cases.py','--spec',str(p/'missing.json'),'--out',str(p/'out.json')],['report.py','--input',str(report),'--out',str(p/'missing/out.md')]]
            for args in calls:
                with self.subTest(args=args):
                    result=subprocess.run([sys.executable,str(SCRIPTS/args[0])]+args[1:],capture_output=True,text=True)
                    self.assertEqual(result.returncode,2);self.assertIn('Input error:',result.stderr);self.assertNotIn('Traceback',result.stderr)

    def test_cli_input_overwrite_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=pathlib.Path(tmp);source=p/'input.json';outputs=p/'outputs.json';outputs.write_text('[]')
            calls=[('evaluate.py',[CASE],['--cases',str(source),'--outputs',str(outputs),'--report',str(source)]),('create_cases.py',{'task':'Museum','scenarios':[CASE]},['--spec',str(source),'--out',str(source)]),('report.py',REPORT,['--input',str(source),'--out',str(source)])]
            for script,value,args in calls:
                source.write_text(json.dumps(value));before=source.read_bytes()
                with self.subTest(script=script):
                    result=subprocess.run([sys.executable,str(SCRIPTS/script)]+args,capture_output=True,text=True)
                    self.assertEqual(result.returncode,2);self.assertEqual(source.read_bytes(),before)

if __name__=='__main__':unittest.main()
