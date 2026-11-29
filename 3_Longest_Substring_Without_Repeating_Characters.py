class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        left = 0
        best_length = 0
        substring_dict={}
        for right in range(0, len(s)):
            if s[right]  in substring_dict: #s = 'abcdabcbb'
                left = max(left, substring_dict[s[right]] + 1 )
            substring_dict[s[right]] = right
            best_length = max(best_length, right - left + 1)
        return best_length







if __name__ == "__main__":
    s = 'abcdabcbb'

    solution = Solution()
    k = solution.lengthOfLongestSubstring(s)
    print("length of substring:", k)


