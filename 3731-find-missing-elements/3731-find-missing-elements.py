class Solution(object):
    def findMissingElements(self, nums):
        smallest = min(nums)
        largest = max(nums)
        result = []

        for i in range(smallest, largest+1):
            if i not in nums:
              result.append(i)

        return result