class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) == 2:
            return [0,1]
        tmp = sorted(nums.copy())
        lft = 0
        rght = len(tmp) - 1
        tmpsclr = tmp[lft] + tmp[rght]
        while tmpsclr != target:
            tmpsclr = tmp[lft] + tmp[rght]
            if tmpsclr > target:
                rght -= 1
            elif tmpsclr < target:
                lft += 1
        
        test = True
        for i in range(len(nums)-1,-1,-1):
            if nums[i] == tmp[rght] and test:
                ridx = i
                test = False
            
            elif nums[i] == tmp[lft]:
                lidx = i
        print(ridx)
        print(lidx)
        
        #print(tmp[lft],tmp[rght])
        if ridx >= lidx:
            return [lidx,ridx]
        else:
            return [ridx,lidx]
        