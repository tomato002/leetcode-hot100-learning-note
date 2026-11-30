"""
33. 搜索旋转排序数组 · Medium
https://leetcode.cn/problems/search-in-rotated-sorted-array/

思路：二分时 [lo, mid] 和 [mid, hi] 至少有一半是有序的。判断哪一半有序，
再看 target 是否落在这一半的区间内，决定移动 lo 还是 hi。

复杂度：时间 O(log n)，空间 O(1)

易错点：判断左半有序用 nums[lo] <= nums[mid]（带等号，处理只剩两个元素）；
区间判断也要带等号，否则会漏掉端点。
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            if nums[lo] <= nums[mid]:
                # 左半段有序
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:
                # 右半段有序
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return -1
