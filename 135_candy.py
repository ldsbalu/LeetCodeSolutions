class Solution(object):
    def candy(self, ratings):
        """
        :type citations: List[int]
        :rtype: int
        """

        ratings = [1, 2, 3, 1]
        n = len(ratings)
        candy_count = [1] * n
        for kid in range(1, n):
            if ratings[kid] > ratings[kid - 1]:
                candy_count[kid] = candy_count[kid - 1] + 1
        for kid in range(n - 2, -1, -1):
            if ratings[kid] > ratings[kid + 1]:
                candy_count[kid] = max(candy_count[kid], candy_count[kid + 1] + 1)
        total_candies = sum(candy_count)

        return total_candies






if __name__ == "__main__":
    ratings = [1,0,2]

    solution = Solution()
    k = solution.candy(ratings)

    print(k)


