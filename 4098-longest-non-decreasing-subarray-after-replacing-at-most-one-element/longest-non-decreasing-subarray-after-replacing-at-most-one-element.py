from typing import List


class Solution:

  def longestSubarray(self, nums: List[int]) -> int:
    n = len(nums)
    if n <= 2:
      return n

    # pref[i]: length of longest non-decreasing subarray ending at i
    pref = [1] * n
    for i in range(1, n):
      if nums[i - 1] <= nums[i]:
        pref[i] = pref[i - 1] + 1

    # suff[i]: length of longest non-decreasing subarray starting at i
    suff = [1] * n
    for i in range(n - 2, -1, -1):
      if nums[i] <= nums[i + 1]:
        suff[i] = suff[i + 1] + 1

    ans = max(pref)

    for i in range(n):
      if i == 0:
        ans = max(ans, 1 + suff[1])
      elif i == n - 1:
        ans = max(ans, pref[n - 2] + 1)
      else:
        # Extend either left or right across index i
        ans = max(ans, pref[i - 1] + 1, 1 + suff[i + 1])
        # Merge left and right if index i can bridge them
        if nums[i - 1] <= nums[i + 1]:
          ans = max(ans, pref[i - 1] + 1 + suff[i + 1])

    return ans