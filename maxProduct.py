class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curr_max,glo_max,curr_min=nums[0],nums[0],nums[0]
        for i in range(1,len(nums)):
            if nums[i]<0:
                curr_max,curr_min=curr_min,curr_max
            curr_min=min(curr_min*nums[i],nums[i])
            curr_max=max(curr_max*nums[i],nums[i])
            glo_max=max(glo_max,curr_max)
        return glo_max
