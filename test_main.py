import itertools, re
from thompson import matches


def test_against_re():
    for pattern in ("a(b|c)*", "(ab)+c?", "a|b|cc"):
        for n in range(5):
            for word in map("".join, itertools.product("abc", repeat=n)):
                assert matches(pattern, word) == bool(re.fullmatch(pattern, word)), (pattern, word)
