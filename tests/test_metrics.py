import unittest
from generate import generate
from analyze import summarize, experiment
class MetricsTest(unittest.TestCase):
    def test_data(self):
        df=generate()
        self.assertTrue(df.user_id.is_unique)
        self.assertTrue((df.retained_d7<=df.activated).all())
        self.assertEqual(summarize(df).users.sum(),len(df))
        self.assertTrue(0<=experiment(df)<=1)
if __name__=='__main__':
    unittest.main()
