import pytest
from streak import longest_positive_streak

def test_empty_list():
    """Test that an empty list returns a streak of 0."""
    assert longest_positive_streak([]) == 0, "Should be 0 for an empty list"

def test_no_positive_numbers():
    """Test a list with no positive numbers."""
    assert longest_positive_streak([0, -1, -5, -10]) == 0, "Should be 0 if no positive numbers"

def test_all_positive_numbers():
    """Test a list with all positive numbers."""
    assert longest_positive_streak([1, 2, 3, 4, 5]) == 5, "Should be the length of the list"

def test_simple_streak():
    """Test a simple case with one streak."""
    assert longest_positive_streak([1, 2, 0, 3, 4, 5]) == 3, "The longest streak is 3"

def test_multiple_streaks():
    """Test multiple streaks to find the longest."""
    assert longest_positive_streak([1, 2, 0, 3, 4, 0, 1, 2, 3, 4, 5]) == 5, "The last streak is the longest"
    assert longest_positive_streak([1, 2, 3, 4, 5, 0, 1, 2, 0, 3, 4]) == 5, "The first streak is the longest"
    assert longest_positive_streak([1, 0, 2, 3, 0, 4, 5, 6, 0, 7]) == 3, "The middle streak is the longest"

def test_streaks_with_negatives():
    """Test that negative numbers break the streak."""
    assert longest_positive_streak([1, 2, -1, 3, 4, 5]) == 3, "Negative numbers should break the streak"

def test_streak_at_end():
    """Test when the longest streak is at the end of the list."""
    assert longest_positive_streak([1, 0, 2, 3, 4, 5, 6]) == 5, "The streak at the end should be counted"

def test_single_element_list():
    """Test lists with a single element."""
    assert longest_positive_streak([1]) == 1, "A single positive number is a streak of 1"
    assert longest_positive_streak([0]) == 0, "A single zero is a streak of 0"
    assert longest_positive_streak([-1]) == 0, "A single negative number is a streak of 0"