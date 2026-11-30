"""
215. 数组中的第K个最大元素 · Medium
https://leetcode.cn/problems/kth-largest-element-in-an-array/

思路：快速选择。第 k 大等价于升序下标 n - k。用 Hoare 划分，每次只递归
进入包含目标下标的一侧。枢轴取 lo、mid、hi 三者的中位数，避免有序输入退化。

复杂度：时间 平均 O(n)，最坏 O(n²)，空间 O(1)

易错点：目标下标是 n - k，而不是 k；Hoare 划分返回后左段为 [lo, p]，
右段为 [p + 1, hi]，收缩区间时别写成 p ± 1 的 Lomuto 形式。
"""


class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        target = len(nums) - k

        def partition(lo: int, hi: int) -> int:
            # 三数取中，减少退化概率
            mid = (lo + hi) // 2
            if nums[lo] > nums[mid]:
                nums[lo], nums[mid] = nums[mid], nums[lo]
            if nums[mid] > nums[hi]:
                nums[mid], nums[hi] = nums[hi], nums[mid]
            if nums[lo] > nums[mid]:
                nums[lo], nums[mid] = nums[mid], nums[lo]
            pivot = nums[mid]

            i, j = lo, hi
            while True:
                while nums[i] < pivot:
                    i += 1
                while nums[j] > pivot:
                    j -= 1
                if i >= j:
                    return j
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j -= 1

        lo, hi = 0, len(nums) - 1
        while lo < hi:
            p = partition(lo, hi)
            if p < target:
                lo = p + 1
            else:
                hi = p
        return nums[lo]
