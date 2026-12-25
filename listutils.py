def reverse_list(nums):
    """Return a new list with the items in reverse order."""
    result = []
    for i in range(len(nums) - 1, -1, -1):
        result.append(nums[i])
    return result


def find_max(nums):
    """Return the largest item. Raise ValueError for an empty list."""
    if not nums:
        raise ValueError("find_max() needs a non-empty list")
    largest = nums[0]
    for n in nums[1:]:
        if n > largest:
            largest = n
    return largest



def count_evens(nums):
    """Return how many numbers in the list are even."""
    count = 0
    for n in nums:
        if n % 2 == 0:
            count += 1
    return count