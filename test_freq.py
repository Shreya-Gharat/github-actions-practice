from freq import count_frequencies, find_duplicates


def test_count_frequencies():
    assert count_frequencies(["a", "b", "a"]) == {"a": 2, "b": 1}


def test_count_frequencies_empty():
    assert count_frequencies([]) == {}


def test_find_duplicates():
    assert find_duplicates([1, 2, 3, 2, 1, 4]) == [1, 2]


def test_find_duplicates_none():
    assert find_duplicates([1, 2, 3]) == []