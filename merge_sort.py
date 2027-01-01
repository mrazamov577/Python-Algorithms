"""Merge sort for integer lists. Time O(n log n), peak extra space O(n)."""


def merge_sort(numbers: list[int]) -> list[int]:
    """Return a sorted copy, keeping equal elements in their original order.

    >>> merge_sort([8, 3, -1, 3])
    [-1, 3, 3, 8]
    >>> merge_sort([])
    []
    """
    if len(numbers) < 2:
        return numbers.copy()

    mid = len(numbers) // 2
    left = merge_sort(numbers[:mid])
    right = merge_sort(numbers[mid:])

    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        # Take ties from the left to preserve the original order.
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result
