from typing import List


def three_sum(nums: List[int]) -> List[List[int]]:
    """
    Return all unique triplets [a, b, c] such that a + b + c == 0.

    Uses sorting + two pointers in O(n^2) time.
    """
    nums.sort()
    result: List[List[int]] = []
    n = len(nums)

    for i in range(n - 2):
        # Skip duplicate anchors.
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        # Since array is sorted, no need to continue if anchor is positive.
        if nums[i] > 0:
            break

        left, right = i + 1, n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]

            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1

                # Skip duplicate values after finding a valid triplet.
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

    return result


if __name__ == "__main__":
    sample = [-1, 0, 1, 2, -1, -4]
    print(three_sum(sample))
