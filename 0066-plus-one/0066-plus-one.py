class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        a=0
        l=len(digits)
        for i in digits:
            a+=i*10**(l-1)
            l-=1
        a=a+1 
        b=[]
        c=str(a)
        for i in list(c):
            b.append(int(i))
        return b

