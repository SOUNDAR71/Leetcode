class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        result = {}

        for num in nums:
            if num in result :
                return True
        
            result[num] = True
        return False
        