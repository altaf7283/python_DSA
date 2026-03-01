from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    """
    Return indices of the two numbers such that they add up to target.

    Assumes exactly one valid answer exists and the same element
    cannot be used twice.
    """
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

    # If no solution exists, return an empty list.
    return []


if __name__ == "__main__":
    sample_nums = [2, 7, 11, 15]
    sample_target = 9
    print(two_sum(sample_nums, sample_target))
