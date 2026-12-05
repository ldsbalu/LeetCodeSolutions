class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        isomorphic_dict ={}
        for  s_char, t_char in zip(s,t):
            if s_char not in  isomorphic_dict:
                if t_char not in isomorphic_dict.values():
                    isomorphic_dict[s_char] = t_char
                else:
                    return False
            else:
                if isomorphic_dict[s_char] != t_char:
                    return False

        return True


        # for i, (char1, char2) in enumerate(zip(s1, s2)):
        #     print(f"Index {i}: {char1}, {char2}")


if __name__ == "__main__":
    s = 'add'
    t = 'elg'

    solution = Solution()
    k = solution.isIsomorphic(s, t)
    print("isIsomorphic: ", k)



# s = 'add'
# t = 'egl'
#
# for i, (s_char, t_char) in enumerate(zip(s,t)):
#      print(f"Index {i}: {s_char}, {t_char}")