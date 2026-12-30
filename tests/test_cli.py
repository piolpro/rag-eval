import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

class RagCliTests(unittest.TestCase):
    def run_cli(self, *args):
        env = dict(os.environ, PYTHONPATH=str(Path(__file__).resolve().parents[1] / "src"))
        return subprocess.run([sys.executable, "-m", "rag_eval.cli", *args], env=env,
                              capture_output=True, text=True)

    def test_gates(self):
        with tempfile.TemporaryDirectory() as tmp:
            p, q = Path(tmp, "before"), Path(tmp, "after")
            p.write_text(json.dumps({"k":5,"cases":[{"id":"a","recall_at_k":1.0}]}))
            q.write_text(json.dumps({"k":5,"cases":[]}))
            result = self.run_cli("compare", str(p), str(q), "--fail-on-regression")
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertEqual(json.loads(result.stdout)["missing_cases"], ["a"])
            q.write_text(json.dumps({"k":2,"cases":[]}))
            self.assertEqual(self.run_cli("compare", str(p), str(q)).returncode, 2)
            self.assertEqual(self.run_cli("evaluate", "absent", "--k", "0").returncode, 2)
