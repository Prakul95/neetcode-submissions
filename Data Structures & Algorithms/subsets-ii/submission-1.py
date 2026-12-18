class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        

        # return all possible subsets.
        # must not contain duplicates.
        nums.sort()
        res = set()
        def dfs(index, temp):
            # ans = tuple(temp[:])
            # if ans in res:
            #     return 
            if index == len(nums):
                res.add(tuple(temp[:]))
                return

            for i in range(index, len(nums)):
                temp.append(nums[i])
                dfs(i+1, temp[:])
                temp.pop()
                dfs(i+1, temp[:])
            return 
        
        dfs(0, [])

        return list(res)