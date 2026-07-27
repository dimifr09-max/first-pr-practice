def reverse(text):
    """Return the reversed string."""
    return text[::-1]


def is_palindrome(text):
    """Return True if text reads the same forwards and backwards."""
    normalized = text.lower().replace(" ", "")
    return normalized == normalized[::-1]


def title_case(text):
    """Return text with the first letter of each word capitalized."""
    return " ".join(word.capitalize() for word in text.split(" "))
