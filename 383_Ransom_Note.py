class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        final_dic = {}
        for i in magazine:
            final_dic[i] = final_dic.get(i, 0) + 1
        for i in ransomNote:
            final_dic[i] = final_dic.get(i, 0) - 1
            if final_dic[i] < 0: return False
        return True



if __name__ == "__main__":
    ransomNote = "aa"
    magazine = "ab"

    solution = Solution()
    k = solution.canConstruct(ransomNote, magazine)

    print(k)









