"""Regression tests for the certificate and graph predicates."""
import unittest
from verify import trees_ok, decode, cycle, bad_cut


class Tests(unittest.TestCase):
    def test_triangle(self):
        g = decode("Bw", 3)
        self.assertTrue(cycle(g, 0, {1, 2}))
        self.assertFalse(bad_cut(g))
        trees_ok(g, [[[0,1],[1,2]], [[1,2],[2,0]], [[2,0],[0,1]]])
        with self.assertRaises(AssertionError):
            trees_ok(g, [[[0,1],[1,2]]])  # equality at vertex 1
        with self.assertRaises(AssertionError):
            trees_ok(g, [[[0,1],[1,0]]])

    def test_path(self):
        g = decode("Bg", 3)
        self.assertTrue(bad_cut(g))
        self.assertFalse(cycle(g, 0, {1, 2}))
        with self.assertRaises(AssertionError):
            trees_ok(g, [[[0,1],[1,2]], [[1,2],[2,0]], [[2,0],[0,1]]])


if __name__ == "__main__":
    unittest.main()
