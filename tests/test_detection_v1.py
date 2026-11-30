"""v1 탐지(experiments/run_detection_v1.py) 단위 테스트. 작은 합성 입력, 실제 데이터 아님.

원 코드: 팀 원본 HAI_Project/test_pipeline.py (commit ff899ba).
[통합 2026-11-29] 탐지·레이블 정렬 테스트만 옮겼다. PCY·MinHash·창 테스트는
tests/test_pcy.py, tests/test_retrieval.py, tests/test_common.py 가 맡는다.
"""
import unittest
import numpy as np
import pandas as pd
from experiments.run_detection_v1 import metrics, intervals, sqdist

class DetectionV1Tests(unittest.TestCase):
 def test_intervals(self):
  self.assertEqual(intervals([0,1,1,0,1]),[(1,3),(4,5)])
 def test_metrics(self):
  r=metrics([0,1,1,0],[0,1,0,1]);self.assertEqual(r['tp'],1);self.assertAlmostEqual(r['f1'],.5);self.assertEqual(r['event_recall'],1);self.assertEqual(r['delay_median_s'],0)
 def test_zero_baseline(self):
  r=metrics([0,1],[0,0]);self.assertEqual(r['f1'],0);self.assertIsNone(r['delay_median_s'])
 def test_distance(self):
  np.testing.assert_allclose(sqdist(np.array([[0.,0.],[3.,4.]]),np.array([[0.,0.]])),[[0],[25]])
 def test_label_minute_alignment(self):
  a=pd.Series(pd.to_datetime(['2022-08-17 00:00:01','2022-08-17 00:00:02']))
  b=pd.Series(pd.to_datetime(['2022-08-17 00:00','2022-08-17 00:00']))
  self.assertTrue(a.dt.floor('min').equals(b));self.assertFalse(b.is_unique)
if __name__=='__main__':unittest.main(verbosity=2)
