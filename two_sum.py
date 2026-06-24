class Solution:
    def twoSum(self ,nums , target):
        seen = {} #an empty dictionary to store seen numbers

        for i in range(len(nums)):
            num = nums[i]
            complement = target - num #the num we need

            # to check if we already saw the complement
            if complement in seen:
                return [seen[complement],i]
            
            #store current num and its index
            seen[num] = i
        