class Solution(object):
    def minimumPairRemoval(self, nums):
       count = 0 
        
       while True:
            sorted_array = True

            for i in range(len(nums) - 1):
                if nums[i] > nums[i + 1]:
                    sorted_array = False
                    break
            if sorted_array:
                return count

            min_sum = float('inf')
            index = 0 

            for i in range(len(nums) - 1):
                pair_sum = nums[i] + nums[i + 1]

                if pair_sum < min_sum:
                   min_sum = pair_sum
                   index = i

            nums[index] = min_sum
            nums.pop(index + 1)

            count += 1

