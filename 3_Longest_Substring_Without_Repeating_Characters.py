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
            current_s_value = s[right]
            if current_s_value in substring_dict: #s = 'pwwkewxpw'
                left = max(left, substring_dict[current_s_value] + 1 )
            substring_dict[current_s_value] = right
            best_length = max(best_length, right - left + 1)
        return best_length







if __name__ == "__main__":
    s = 'pwwkewxpw'

    solution = Solution()
    k = solution.lengthOfLongestSubstring(s)
    print("length of substring:", k)


