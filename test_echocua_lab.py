import unittest
from fractions import Fraction

from echocua_lab import (
    DECODE_SPEEDUP,
    E2E_REDUCTION,
    decode_cut,
    decode_time_remaining,
    e2e_remaining,
    e2e_speedup,
    expected_accepted,
    implied_decode_share,
    overlap_saving,
)


class TestEchoCUA(unittest.TestCase):
    def test_decode_remaining_low(self):
        self.assertEqual(decode_time_remaining(DECODE_SPEEDUP[0]), Fraction(20, 31))

    def test_decode_remaining_high(self):
        self.assertEqual(decode_time_remaining(DECODE_SPEEDUP[1]), Fraction(100, 309))

    def test_decode_cut_low(self):
        self.assertEqual(decode_cut(DECODE_SPEEDUP[0]), Fraction(11, 31))

    def test_decode_cut_high(self):
        self.assertEqual(decode_cut(DECODE_SPEEDUP[1]), Fraction(209, 309))

    def test_speedup_range_ratio_near_two(self):
        ratio = DECODE_SPEEDUP[1] / DECODE_SPEEDUP[0]
        self.assertEqual(ratio, Fraction(309, 155))
        self.assertLess(ratio, 2)

    def test_e2e_remaining(self):
        self.assertEqual(e2e_remaining(E2E_REDUCTION[0]), Fraction(603, 1000))
        self.assertEqual(e2e_remaining(E2E_REDUCTION[1]), Fraction(231, 500))

    def test_e2e_speedup_implied(self):
        self.assertEqual(e2e_speedup(E2E_REDUCTION[0]), Fraction(1000, 603))
        self.assertEqual(e2e_speedup(E2E_REDUCTION[1]), Fraction(500, 231))

    def test_low_low_pairing_impossible_decode_only(self):
        share = implied_decode_share(E2E_REDUCTION[0], DECODE_SPEEDUP[0])
        self.assertEqual(share, Fraction(12307, 11000))
        self.assertGreater(share, 1)

    def test_high_high_pairing_feasible(self):
        share = implied_decode_share(E2E_REDUCTION[1], DECODE_SPEEDUP[1])
        self.assertEqual(share, Fraction(83121, 104500))
        self.assertLess(share, 1)

    def test_cross_pairings(self):
        low_e2e_high_decode = implied_decode_share(E2E_REDUCTION[0], DECODE_SPEEDUP[1])
        high_e2e_low_decode = implied_decode_share(E2E_REDUCTION[1], DECODE_SPEEDUP[0])
        self.assertEqual(low_e2e_high_decode, Fraction(122673, 209000))
        self.assertEqual(high_e2e_low_decode, Fraction(8339, 5500))
        self.assertGreater(high_e2e_low_decode, 1)

    def test_expected_accepted_toy(self):
        self.assertEqual(expected_accepted(Fraction(1, 2)), 1)
        self.assertEqual(expected_accepted(Fraction(3, 4)), 3)
        with self.assertRaises(ValueError):
            expected_accepted(Fraction(1, 1))

    def test_overlap_saving_toy(self):
        self.assertEqual(overlap_saving(Fraction(3), Fraction(5)), 3)
        self.assertEqual(overlap_saving(Fraction(5), Fraction(3)), 3)


if __name__ == "__main__":
    unittest.main()
