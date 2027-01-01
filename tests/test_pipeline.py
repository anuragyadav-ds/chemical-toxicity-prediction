import unittest
import numpy as np
import pandas as pd
from run import metrics_reg, bootstrap_mae
class TestMetrics(unittest.TestCase):
    def test_perfect_predictions(self):
        m=metrics_reg([1,2,3],[1,2,3])
        self.assertEqual(m["mae"],0)
        self.assertEqual(m["r2"],1)
    def test_bootstrap_is_reproducible(self):
        a=bootstrap_mae([1,2,3],[1,1,1],n=20)
        self.assertEqual(a,bootstrap_mae([1,2,3],[1,1,1],n=20))
        self.assertLessEqual(a[0],a[1])
    def test_semicolon_parser(self):
        from run import load_data
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"sample.csv"; p.write_text("0;1;0;2;3;0.5;0;1;4")
            # The file is a single numeric descriptor row.
            d=load_data(p)
            self.assertEqual(d.shape,(1,9))
            self.assertEqual(d.iloc[0]["lc50_neglog_mol_l"],4)
if __name__=="__main__":
    unittest.main()
