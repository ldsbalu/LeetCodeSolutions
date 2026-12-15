class Solution(object):
    def isHappy(self, n):
        """
        :type citations: List[int]
        :rtype: int
        """
        myset = set()
        while n != 1 and n not in myset:
            myset.add(n)
            n = sum(int(d) ** 2 for d in str(n))
            # total = 0
            # while n > 0:
            #     digit = n % 10
            #     total += digit ** 2
            #     n = n // 10
            # n = total
        return  n == 1





if __name__ == "__main__":
    n = 19

    solution = Solution()
    k = solution.isHappy(n)

    print(k)