from string_ops import (
    reverse_str, to_upper, remove_vowels,
    remove_every_third, letter_counts_map
)

def test_reverse_str():
    assert reverse_str("abc") == "cba"
    assert reverse_str("") == ""
    assert reverse_str("a") == "a"

def test_to_upper():
    assert to_upper("abc") == "ABC"
    assert to_upper("AbC") == "ABC"

def test_remove_vowels():
    assert remove_vowels("Hello") == "Hll"
    assert remove_vowels("AEIOUaeiou") == ""
    assert remove_vowels("xyz") == "xyz"

def test_remove_every_third():
    assert remove_every_third("abcdefghi") == "abdegh"
    assert remove_every_third("123456789") == "124578"
    assert remove_every_third("hi") == "hi"
    assert remove_every_third("") == ""

def test_letter_counts_map():
    result = letter_counts_map("Mississippi")
    expected = {"m":1, "i":4, "s":4, "p":2}
    assert result == expected
