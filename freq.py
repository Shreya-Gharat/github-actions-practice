import os


def count_frequencies(items):
    """Return a dict mapping each item to how many times it appears."""
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


def find_duplicates(items):
    """Return a sorted list of the items that appear more than once."""
    seen = set()
    duplicates = set()
    for item in items:
        if item in seen:
            duplicates.add(item)
        seen.add(item)
    return sorted(duplicates)