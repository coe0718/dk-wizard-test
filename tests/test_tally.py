import unittest

import tally


class Tally(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(tally.mean([1, 2, 3]), 2)

    def test_mean_of_nothing_is_refused(self):
        with self.assertRaises(ValueError):
            tally.mean([])

    def test_chunks_keeps_the_short_last_one(self):
        self.assertEqual(tally.chunks([1, 2, 3], 2), [[1, 2], [3]])

    def test_clamp_at_the_edge(self):
        self.assertEqual(tally.clamp(3, 3, 3), 3)

    def test_clamp_keeps_a_value_inside_the_limits(self):
        self.assertEqual(tally.clamp(5, 1, 10), 5)

    def test_clamp_raises_a_value_below_low(self):
        self.assertEqual(tally.clamp(-4, 1, 10), 1)

    def test_clamp_lowers_a_value_above_high(self):
        self.assertEqual(tally.clamp(11, 1, 10), 10)

    def test_clamp_includes_both_limits(self):
        self.assertEqual(tally.clamp(1, 1, 10), 1)
        self.assertEqual(tally.clamp(10, 1, 10), 10)


if __name__ == "__main__":
    unittest.main()
