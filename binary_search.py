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
    print('All binary search checks passed.')

# Time complexity: O(log n); auxiliary space: O(1).
