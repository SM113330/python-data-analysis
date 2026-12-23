import tempfile
import unittest
from pathlib import Path
from analyze import analyze

class AnalysisTests(unittest.TestCase):
    def test_sample(self):
        result = analyze(Path(__file__).parent / "data" / "sample_sales.csv")
        self.assertEqual(result["accepted_rows"], 5)
        self.assertEqual(result["total_revenue"], "1724.00")
        self.assertEqual(result["revenue_by_category"]["Books"], "550.00")
        self.assertEqual([r["line"] for r in result["rejected_rows"]], [7, 8])

    def test_missing_columns(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "bad.csv"
            file.write_text("wrong,header\na,b\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                analyze(file)

if __name__ == "__main__":
    unittest.main()
