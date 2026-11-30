class Solution(object):
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """

        i = 0
        for ch in t:
           if i < len(s) and ch == s[i]:  i += 1
           if i == len(s): break
        return i == len(s)  # the condition you found

if __name__ == "__main__":

    s = "abc"

    t = "ahbgdc"

    solution = Solution()
    k = solution.isSubsequence(s,t)

    print(k)