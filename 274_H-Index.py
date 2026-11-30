class Solution(object):
    def hIndex(self, citations):
        """
        :type citations: List[int]
        :rtype: int
        """
        citations.sort(reverse = True)
        h=0
        for i in range(len(citations)):
           h = i+1 if i+1 <= citations[i] else h
        return h


if __name__ == "__main__":
    citations = [3, 0, 6, 1, 5]

    solution = Solution()
    k = solution.hIndex(citations)

    print(k)