class Solution(object):
    def isAnagram(self, s, t):
        s_dict = {}
        t_dict ={}
        for char_s, char_t in zip(s,t):
            if char_s not in s_dict:
                s_dict[char_s] = 0
            s_dict[char_s] +=1
            if char_t not in t_dict:
                t_dict[char_t] = 0
            t_dict[char_t] += 1
        return s_dict == t_dict





if __name__ == "__main__":
    s = "anaram"
    t = "nagaram"

    solution = Solution()
    k = solution.isAnagram(s,t)

    print(k)
