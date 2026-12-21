"""Black-box CLI checks in a disposable directory."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

CLI = Path(__file__).resolve().parents[1] / 'benchmarks/trials/run.py'


class TrialTest(unittest.TestCase):
    def command(self, *args, fails=False):
        result = subprocess.run([sys.executable, CLI, *args, self.folder],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 2 if fails else 0, result.stderr)
        return result.stderr if fails else result.stdout

    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name) / 'trial'
        self.command('init', 'etching')
        self.file = self.folder / 'A.json'
        self.record = json.loads(self.file.read_bytes())

    def write(self):
        self.file.write_text(json.dumps(self.record), encoding='utf-8')

    def test_freeze_and_reject_overwrite(self):
        raw = (self.folder / 'case.json').read_bytes()
        self.assertEqual(json.loads(raw)['id'], 'etching')
        for method in 'ABCD':
            row = json.loads((self.folder / f'{method}.json').read_bytes())
            self.assertEqual(row['method'], method)
            self.assertEqual(row['caseSha256'], sha256(raw).hexdigest())
            self.assertEqual(row['status'], 'Not Tested')
            self.assertIsNone(row['costUSD'])
        self.record['notes'] = 'keep me'
        self.write()
        self.command('init', 'kv-cache', fails=True)
        self.assertEqual(json.loads(self.file.read_bytes()), self.record)
        self.assertEqual((self.folder / 'case.json').read_bytes(), raw)

    def test_tamper_detection(self):
        (self.folder / 'case.json').write_bytes(b'{"title":"changed"}')
        self.assertIn('fingerprint mismatch', self.command('report', fails=True))

    def test_missing_not_zero(self):
        self.record.update(status='Blocked', notes='first|second\nthird')
        self.write()
        text = self.command('report')
        self.assertIn('Blocked | Not Tested | Not Tested | Not Tested | 未知 | 未知', text)
        self.assertIn('first&#124;second third', text)
        self.record.update(costUSD=0, elapsedSeconds=4)
        self.write()
        self.assertIn('| 4 | 0 |', self.command('report'))
        for bad in (-1, False, 'free', float('nan')):
            self.record['costUSD'] = bad
            self.write()
            self.command('report', fails=True)

    def test_material_and_review(self):
        self.record['artifacts'] = [{'path': 'figure.svg', 'source': 'local'}]
        self.write()
        self.assertIn('rights', self.command('report', fails=True))
        self.record['artifacts'][0]['rights'] = 'unknown'
        self.record['review']['expert'] = 'unverified'
        self.write()
        self.assertIn('invalid status', self.command('report', fails=True))

    def test_missing_or_inconsistent_evidence(self):
        initial = self.record.copy()
        for key in ('revision', 'tools', 'elapsedSeconds', 'notes', 'artifacts'):
            self.record = {k: v for k, v in initial.items() if k != key}
            self.write()
            self.command('report', fails=True)
        self.record = dict(initial, revision='0' * 40)
        self.write()
        self.assertIn('revision mismatch', self.command('report', fails=True))
        self.record = dict(initial, status='Passed')
        self.write()
        self.assertIn('tools and artifacts', self.command('report', fails=True))
        self.record.update(tools={'runner': 'v1'},
                           artifacts=[dict(path='A.svg', source='fixture', rights='local')])
        self.write()
        self.assertIn('程式繪製 | Passed', self.command('report'))
