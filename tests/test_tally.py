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

    def test_total(self):
        self.assertEqual(tally.total([1, 2, 3]), 6)
        self.assertEqual(tally.total([]), 0)


if __name__ == "__main__":
    unittest.main()
