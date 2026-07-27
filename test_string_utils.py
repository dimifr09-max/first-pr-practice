from string_utils import reverse, is_palindrome, title_case


def test_reverse():
    assert reverse("hello") == "olleh"


def test_is_palindrome():
    assert is_palindrome("racecar") is True
    assert is_palindrome("hello") is False
