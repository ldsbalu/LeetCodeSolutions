class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """

        left_pointer = 0
        right_pointer =  len(numbers) -1
        while left_pointer < right_pointer:
            if numbers[left_pointer]+numbers[right_pointer] > target:
                right_pointer -= 1
            elif numbers[left_pointer]+numbers[right_pointer] < target:
                left_pointer+=1
            else:
                return [left_pointer+1, right_pointer+1]


if __name__ == "__main__":
    numbers =[2,3,4]
    target = 6

    solution = Solution()
    k = solution.twoSum(numbers, target)

    print(k)