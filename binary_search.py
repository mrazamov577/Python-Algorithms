"""Binary search practice for ascending sorted integer lists."""


def binary_search(numbers: list[int], target: int) -> int:
    """Return the first matching index, or -1 if the target is absent."""
    left, right = 0, len(numbers) - 1
    match = -1
    while left <= right:
        mid = (left + right) // 2
        if numbers[mid] < target:
            left = mid + 1
        else:
            if numbers[mid] == target:
                match = mid
            # Earlier matches can only be to the left.
            right = mid - 1
    return match


def search_range(numbers: list[int], target: int) -> tuple[int, int]:
    """Return inclusive first and last indices in ascending order, or (-1, -1).

    >>> search_range([1, 3, 3, 3, 7], 3)
    (1, 3)
    """
    first = binary_search(numbers, target)
    if first == -1:
        return (-1, -1)

    # Find the first value greater than target, or the end of the list.
    left, right = first + 1, len(numbers)
    while left < right:
        mid = (left + right) // 2
        if numbers[mid] <= target:
            left = mid + 1
        else:
            right = mid
    return (first, left - 1)


def count_occurrences(numbers: list[int], target: int) -> int:
    """Count matches in a sorted list without scanning the repeated values.

    >>> count_occurrences([1, 3, 3, 3, 7], 3)
    3
    """
    first, last = search_range(numbers, target)
    return 0 if first == -1 else last - first + 1


if __name__ == '__main__':
    values = [2, 5, 8, 12, 16, 23, 38]
    assert binary_search(values, 12) == 3
    assert binary_search(values, 2) == 0
    assert binary_search(values, 38) == 6
    assert binary_search(values, 10) == -1
    assert binary_search([], 10) == -1
    assert binary_search([1, 3, 3, 3, 7], 3) == 1
    assert binary_search([4, 4, 4], 4) == 0
    assert binary_search([-5, -2, -2], -2) == 1
    assert search_range([], 2) == (-1, -1)
    assert search_range(values, 10) == (-1, -1)
    assert search_range(values, 12) == (3, 3)
    assert search_range([1, 3, 3, 3, 7], 3) == (1, 3)
    assert search_range([4, 4, 4], 4) == (0, 2)
    assert search_range([-5, -2, -2], -2) == (1, 2)
    assert count_occurrences([], 1) == 0
    assert count_occurrences(values, 10) == 0
    assert count_occurrences(values, 12) == 1
    assert count_occurrences([-3, -3, -3, 2], -3) == 3
    print('All binary search checks passed.')

# Time complexity: O(log n); auxiliary space: O(1).
