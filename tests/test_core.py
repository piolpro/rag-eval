import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rag_eval.core import citation_coverage, compare_reports, evaluate, recall_at_k, reciprocal_rank

class RagEvalTests(unittest.TestCase):
    def test_metrics(self):
        self.assertEqual(recall_at_k(["a"], ["b", "a"], 2), 1.0)
        self.assertEqual(reciprocal_rank(["a"], ["b", "a"]), 0.5)
        self.assertEqual(citation_coverage(["a"], ["a", "b"]), 1.0)

    def test_evaluate_and_compare(self):
        report = evaluate([{"id":"q","relevant":["a"],"retrieved":["a"],"answer_citations":["a"]}])
        self.assertEqual(report["mean_recall_at_k"], 1.0)
        worse = evaluate([{"id":"q","relevant":["a"],"retrieved":["b"]}])
        self.assertTrue(compare_reports(report, worse)["regressions"])

if __name__ == "__main__":
    unittest.main()
