class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        res = []
        
        def backtrack(start, path):
            res.append(list(path))   # store current subset
            for i in range(start, len(nums)):
                path.append(nums[i])        # include nums[i]
                backtrack(i + 1, path)      # recurse
                path.pop()                  # backtrack (remove last element)
        
        backtrack(0, [])
        return res
