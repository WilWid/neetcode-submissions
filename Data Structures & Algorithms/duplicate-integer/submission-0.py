class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        tmp = sorted(nums)
        for i in range(1,len(tmp)):
            if tmp[i-1] == tmp[i]:
                return True
        return False