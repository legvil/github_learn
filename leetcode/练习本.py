from typing import List
class Solution(object):
    def treeSum(self,nums:List[int])->List[List[int]]:
        n = len(nums)
        nums.sort()
        result = list()
        #思路回忆：首先对数组进行排序，i从大到小开始遍历。i+j+k=0,故j+k=-i,对于每个不同的-i，找到所有的j，k
        for i in range(n):
            if nums[i] == nums[i+1]:
                continue
            else:
                j = i+1
                k = n-1
                while j < k:
                    if nums[j] + nums[k]+ nums[i] < 0:
                        j += 1
                    elif nums[j] + nums[k] + nums[i] >0:
                        k -= 1
                    else:
                        result.append([i,j,k])

        return result


