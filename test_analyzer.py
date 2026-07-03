import math

from analyzer import analyze, calculate_entropy


def test_empty_password_zero_entropy():
    assert calculate_entropy("") == 0.0


def test_entropy_grows_with_length():
    assert calculate_entropy("abcdefghij") > calculate_entropy("abc")


def test_entropy_grows_with_charset():
    assert calculate_entropy("aA1!aA1!") > calculate_entropy("aaaaaaaa")


def test_known_entropy_value():
    expected = 8 * math.log2(26)
    assert math.isclose(calculate_entropy("abcdefgh"), expected)


def test_labels_band():
    assert analyze("a").label == "Muito fraca"
    assert analyze("Tr0ub4dour&3xtraL0ngP@ssphrase!!").label in (
        "Forte",
        "Muito forte",
    )
