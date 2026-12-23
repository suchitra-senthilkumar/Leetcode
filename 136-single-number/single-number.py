class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        done=[]
        for i in nums:
            if i not in done:
                if nums.count(i)==1:
                    return i
                    break
                else:
                    done.append(i)
