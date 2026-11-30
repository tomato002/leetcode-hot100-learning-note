"""
4. 寻找两个正序数组的中位数 · Hard
https://leetcode.cn/problems/median-of-two-sorted-arrays/

思路：在较短的数组上二分分割点 i，令 j = (m + n + 1) // 2 - i，
使两个数组的左半部分一共 half 个元素。当 left1 <= right2 且 left2 <= right1
时分割合法：总长为奇数取左半最大值，偶数取左半最大与右半最小的平均值。

复杂度：时间 O(log(min(m, n)))，空间 O(1)

易错点：始终对较短数组二分，保证 j 不越界；越界一侧用 ±inf 填充；
先交换数组让 nums1 更短，不要合并数组。
"""


class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        half = (m + n + 1) // 2
        lo, hi = 0, m

        while lo <= hi:
            i = (lo + hi) // 2
            j = half - i

            left1 = nums1[i - 1] if i > 0 else float("-inf")
            right1 = nums1[i] if i < m else float("inf")
            left2 = nums2[j - 1] if j > 0 else float("-inf")
            right2 = nums2[j] if j < n else float("inf")

            if left1 <= right2 and left2 <= right1:
                if (m + n) % 2 == 1:
                    return float(max(left1, left2))
                return (max(left1, left2) + min(right1, right2)) / 2
            if left1 > right2:
                hi = i - 1
            else:
                lo = i + 1

        raise ValueError("unreachable")
