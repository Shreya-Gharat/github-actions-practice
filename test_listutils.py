import pytest

from listutils import count_evens, find_max, reverse_list


def test_reverse_list():
    assert reverse_list([1, 2, 3]) == [3, 2, 1]


def test_reverse_empty_list():
    assert reverse_list([]) == []


def test_find_max():
    assert find_max([3, 9, 2]) == 9


def test_find_max_negative_numbers():
    assert find_max([-5, -2, -9]) == -2


def test_find_max_empty_list_raises():
    with pytest.raises(ValueError):
        find_max([])



def test_count_evens():
    assert count_evens([2, 4, 6, 1]) == 3
    assert count_evens([]) == 0