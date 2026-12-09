"""
Problem 1: Transaction Segments
You are given:

An integer n , the length of an array.
An integer k (1 ≤ k ≤ n).
An integer array transactionValues of length n , where transactionValues[i] represents the transaction amount at time i (0-based index).
A contiguous segment transactionValues[l..r] (where 0 ≤ l ≤ r < n) is called strictly increasing if:

For every i with l ≤ i < r , we have transactionValues[i] < transactionValues[i + 1] .
Your task is to count how many contiguous subarrays of length exactly k are strictly increasing.

Formally, count the number of starting indices s such that:

0 ≤ s ≤ n - k , and
transactionValues[s] < transactionValues[s + 1] < ... < transactionValues[s + k - 1] .
Input

n , k
Array transactionValues[0..n-1]
Output

A single integer: the number of strictly increasing contiguous subarrays of length exactly k .
Design an algorithm that runs efficiently for large n (e.g., up to around 2 × 10^5).
"""

class Solution(object):
    def lengthOfLongestSubarray(self, transactions, k):
        """
        :type transactions: list
        :rtype: int
        """
        # l = 0
        # r = 1
        # while l < r < k:
        #     if l > r:
        #         r += 1
        #     else:
        #         l += 1

        r = 1
        count = 0
        if k == 1:
            count = len(transactions)  # think: what does a window of size 1 mean?
        for i in range(1, len(transactions)):
            if transactions[i-1] < transactions[i]:  # compare a[i-1] and a[i]
                r += 1
            else:
                r = 1
            if r>=k:  # compare cur and k
                count += 1

        return count



if __name__ == "__main__":
    transactions =  [1, 3, 5, 4, 6, 7]
    k = 3

    solution = Solution()
    k = solution.lengthOfLongestSubarray(transactions, k)
    print("count of non decreasing subarray:", k)

# transactions =  [1, 3, 5, 4, 6, 7]
# k = 3

