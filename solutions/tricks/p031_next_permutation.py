"""
31. 下一个排列 · Medium
https://leetcode.cn/problems/next-permutation/

思路：从右向左找第一个满足 nums[i] < nums[i+1] 的位置 i（最靠右的
「上升点」）。若存在，再从右向左找第一个大于 nums[i] 的数 nums[j] 并交换；
最后把 i 后面的部分反转（它原本降序，反转后变升序），得到恰好大一点的下一个排列。
若不存在上升点，说明已是最大排列，整体反转得到最小排列。

复杂度：时间 O(n)，空间 O(1)

易错点：找 j 时必须是严格大于 nums[i]；反转的是 i+1 到末尾，不是整个数组。
"""


class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        n = len(nums)
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        if i >= 0:
            j = n - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        left, right = i + 1, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
