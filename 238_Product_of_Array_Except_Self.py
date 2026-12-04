from multiprocessing.connection import answer_challenge


class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """


        n = len(nums)
        left = [1] * n
        for i in range(1, n):
            left[i] = left[i-1] * nums[i-1]
        right = [1] * n
        for i in range(n - 2, -1, -1):
            right[i] = right[i+1]*nums[i+1]
        answer = [1] * n
        for i in range(n):
            answer[i] = left[i] * right[i]
        return answer

        # n = len(nums)
        # answer = [1] * n
        # for i in range(1, n):
        #     answer[i] = answer[i - 1] * nums[i - 1]  # answer holds left products
        #
        # r = 1
        # for i in range(n - 1, -1, -1):
        #     answer[i] *= r  # step A
        #     r *= nums[i]
        #     print(nums)# step B
        # return answer




if __name__ == "__main__":

    nums = [1,2,3,4]
    solution = Solution()
    k = solution.productExceptSelf(nums)

    print(k)