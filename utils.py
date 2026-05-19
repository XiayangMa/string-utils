def reverse(s):
    return s[::-1]


def is_palindrome(s):
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def word_count(s):
    if not s.strip():
        return 0
    return len(s.split())


def truncate(s, max_len, ellipsis=False):
    if len(s) <= max_len:
        return s
    if ellipsis:
        return s[:max_len - 3] + "..."
    return s[:max_len]
