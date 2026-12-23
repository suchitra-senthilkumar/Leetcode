class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        seen=set()
        for i in nums:
            if i not in seen:
                seen.add(i)
            else:
                seen.remove(i)
        return seen.pop()
        ''' the worst time complexity tht i tried to do 
        done=[]
        for i in nums:
            if i not in done:
                if nums.count(i)==1:
                    return i
                    break
                else:
                    done.append(i)
'''
