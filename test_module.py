from sea_level_predictor import draw_plot
import unittest

class SeaLevelPredictorTestCase(unittest.TestCase):

    def test_draw_plot(self):
        ax = draw_plot()
        self.assertIsNotNone(ax)

if __name__ == "__main__":
    unittest.main()
