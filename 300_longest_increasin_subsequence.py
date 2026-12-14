from itertools import product
from math import inf, prod


class Solution(object):
    def lengthOfLIS(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # left = 0
        # best_length = 0
        # for right in range(1, len(nums)):#[10,9,2,5,3,7,101,18]
        #     previous_value = nums[right-1]
        #     current_value = nums[right]
        #     if previous_value > current_value:
        #         left = right
        #     else:
        #         best_length = max(right, right-left+1)
        my_list = len(nums)*[1]
        for right in range(1, len(nums)):
            for left in range(0, right):
                previous_number = nums[left]
                current_number = nums[right]
                if current_number > previous_number:
                    my_list[right] = max(my_list[right], my_list[left] + 1)


        return max(my_list)
        # n = len(nums)
        # memo = {}
        #
        # def dp(i):
        #     if i in memo:
        #         return memo[i]
        #     best = 1
        #     for j in range(i):
        #         if nums[j] < nums[i]:
        #            max(dp(j))
        #     memo[i] = best
        #     return best

    def maxSumSlidingWindow(self, nums, k):
        """
            :type nums: List[int]
            :rtype: int
        """
        # max_sum = float(-inf)
        # for i in range(0,len(nums)-k+1):
        #     current_sum = (nums[i:i+k])
        #     if current_sum > max_sum:
        #         max_sum = current_sum
        # return max
        current_sum = sum(nums[:k])
        max_sum = current_sum
        for i in range(0,len(nums)-k):
            current_sum -= nums[i]
            current_sum += nums[i+k]
            if current_sum > max_sum:
                 max_sum = current_sum
        return max_sum

    def maxProductSlidingWindow(self, nums, k):

        current_product = prod(nums[:k])
        max_product = current_product
        for i in range(0, len(nums) - k):
            current_product /= nums[i]
            current_product *= nums[i + k]
            max_product = max(current_product, max_product)
        return max_product

    def CountTargetNum(self, nums, target, k):
        current_sum = sum(nums[:k])
        count = 1 if current_sum == target else 0
        for i in range(0, len(nums) - k):
            current_sum -= nums[i]
            current_sum += nums[i + k]
            if current_sum  ==  target:
                count+=1
        return count

    def has_substring_anagram(self,s, anagram):
        current_anagram = {}
        target = {}
        for ch in anagram:
            target[ch] = target.get(ch, 0) + 1

        for i in range(0, len(s)):
            if s[i] not in current_anagram:
                current_anagram[s[i]] = 1
            else:
                current_anagram[s[i]] += 1

            if i >= len(anagram):
                left = s[i - len(anagram)]
                current_anagram[left] -= 1
                if current_anagram[left] == 0:
                    del current_anagram[left]

            if current_anagram == target:
                return True

        return False


if __name__ == "__main__":
    # s='greyhounds'
    # anagram = 'hoy'
    nums = [2, 1, 5, -4, 6]
    # target  = 7
    k = 3

    solution = Solution()
    k = solution.maxSumSlidingWindow(nums,k)

    print(k)