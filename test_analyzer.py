# test_analyzer.py
import pytest
from analyzer import count_words, count_chars, find_most_common_word

def test_count_words_basic():
    text = "Hello world"
    assert count_words(text) == 2

def test_count_words_empty_string():
    assert count_words("") == 0

def test_count_words_with_punctuation():
    text = "Hello, world!"
    assert count_words(text) == 2

def test_count_chars_basic():
    text = "abc 123"
    #should be 7
    assert count_chars(text) == 7

def test_find_most_common_word_basic():
    text = "cat dog cat dog cat"
    assert find_most_common_word(text) == "cat"

def test_find_most_common_word_tie_breaker():
    text = "pencil pen pencil pen"
    assert find_most_common_word(text) == "pencil"

def test_find_most_common_word_empty():
    assert find_most_common_word("") is None
#code end