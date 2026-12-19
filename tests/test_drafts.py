import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]


class DraftTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for file in ['scripts/new_figure.py', 'benchmarks/cases.json']:
            (self.root/file).parent.mkdir()
            shutil.copy(ROOT/file, self.root/file)

    def invoke(self, *args):
        return subprocess.run([sys.executable, 'scripts/new_figure.py', *args],
                              cwd=self.root, capture_output=True, text=True)

    def test_free_topic_and_no_overwrite(self):
        result = self.invoke('attention', '--brief', '注意力權重', '--audience', 'poster')
        self.assertEqual(result.returncode, 0, result.stderr)
        brief = self.root/'drafts/attention/brief.md'
        self.assertIn('poster', brief.read_text())
        self.assertNotEqual(self.invoke('attention', '--case', 'etching').returncode, 0)
        self.assertIn('注意力權重', brief.read_text())

    def test_all_benchmarks(self):
        cases = json.loads((ROOT/'benchmarks/cases.json').read_text())
        self.assertEqual({c['domain'] for c in cases}, {'AI','ML','Chemistry','Semiconductor'})
        for c in cases:
            name = c['id']
            result = self.invoke(name, '--case', name)
            self.assertEqual(result.returncode, 0, result.stderr)
            target = self.root/'drafts'/name
            for phrase in [c['brief'], c['edit'], *c['mustShow']]:
                self.assertIn(phrase, (target/'brief.md').read_text())
            self.assertIn(c['source'], (target/'knowledge.md').read_text())
            report = json.loads((target/'validation.json').read_text())
            self.assertEqual(set(report['checks'].values()), {'Not Tested'})

    def test_bad_requests(self):
        for args in [('../escape','--brief','x'), ('x','--brief','  '),
                     ('x','--case','missing'), ('x','--case','etching','--audience','poster')]:
            self.assertNotEqual(self.invoke(*args).returncode, 0)
        self.assertFalse((self.root/'drafts').exists())
