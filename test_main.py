import math
import pytest
from main import pool_size, compute_entropy, strength_category


class TestPoolSize:
    def test_empty(self):
        assert pool_size("") == 0

    def test_only_lowercase(self):
        assert pool_size("abc") == 26

    def test_only_uppercase(self):
        assert pool_size("ABC") == 26

    def test_only_digits(self):
        assert pool_size("123") == 10

    def test_only_special(self):
        # special characters, space is one of them
        assert pool_size("!") == 33
        assert pool_size(" ") == 33

    def test_mixed_lower_upper_digit(self):
        assert pool_size("aB1") == 26 + 26 + 10  # 62

    def test_mixed_all_types(self):
        # lower, upper, digit, special -> 26+26+10+33 = 95
        assert pool_size("aB1!") == 95

    def test_fallback_for_non_allowed_characters(self):
        # any char not in allowed set triggers fallback to 95
        assert pool_size("é") == 95
        assert pool_size("aB1!é") == 95

    def test_no_double_counting(self):
        # repeated categories shouldn't grow the pool
        assert pool_size("aaAA11!!") == 95  # all categories present once


class TestComputeEntropy:
    def test_empty_password(self):
        assert compute_entropy("") == 0.0

    def test_single_lower(self):
        expected = math.log2(26)
        assert math.isclose(compute_entropy("a"), expected, rel_tol=1e-9)

    def test_mixed_pool(self):
        # "abcABC123" : lower+upper+digits => pool = 62, length = 9
        expected = 9 * math.log2(62)
        assert math.isclose(compute_entropy("abcABC123"), expected, rel_tol=1e-9)

    def test_special_and_space(self):
        # a single space: pool 33, len 1
        expected = math.log2(33)
        assert math.isclose(compute_entropy(" "), expected, rel_tol=1e-9)

    def test_fallback_pool_entropy(self):
        # "aé" -> fallback pool 95, length 2
        expected = 2 * math.log2(95)
        assert math.isclose(compute_entropy("aé"), expected, rel_tol=1e-9)


class TestStrengthCategory:
    def test_very_weak_boundaries(self):
        assert strength_category(0) == "Very Weak"
        assert strength_category(27) == "Very Weak"

    def test_weak_boundaries(self):
        assert strength_category(28) == "Weak"
        assert strength_category(35) == "Weak"

    def test_reasonable_boundaries(self):
        assert strength_category(36) == "Reasonable"
        assert strength_category(59) == "Reasonable"

    def test_strong_boundaries(self):
        assert strength_category(60) == "Strong"
        assert strength_category(127) == "Strong"

    def test_very_strong(self):
        assert strength_category(128) == "Very Strong"
        assert strength_category(999) == "Very Strong"

    def test_integration_example(self):
        # "aA1!" pool=95, length=4, entropy ~ 26.28 bits → <28 : Very Weak
        entropy = compute_entropy("aA1!")
        assert entropy < 28
        assert strength_category(entropy) == "Very Weak"

        # "CorrectHorseBatteryStaple" lower+upper -> pool=52, len=25, entropy=25*log2(52)≈142.5 → Very Strong
        entropy2 = compute_entropy("CorrectHorseBatteryStaple")
        assert entropy2 > 128
        assert strength_category(entropy2) == "Very Strong"