class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        s=''.join(ch for ch in s if ch.isalnum())
        return s.lower()== s.lower()[::-1]