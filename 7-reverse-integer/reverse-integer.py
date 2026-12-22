class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """

        if x<0:
            x=abs(x)
            new=0
            reverse=0
            while x:
                digit=x%10
                if reverse > (2147483647 - digit) // 10:
                    return 0
                reverse=(reverse*10)+digit
                
                x=x//10
            if reverse > (2**31 - 1) or reverse < -(2**31):
                return 0
            return reverse*(-1)
        else:
            new=0
            reverse=0
            while x:
                digit=x%10
                if reverse > (2147483647 - digit) // 10:
                    return 0
                reverse=(reverse*10)+digit
                
                x=x//10
            if reverse > (2**31 - 1) or reverse < -(2**31):
                return 0
            return reverse