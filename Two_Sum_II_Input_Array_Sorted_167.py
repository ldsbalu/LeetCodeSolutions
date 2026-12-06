class Solution(object):
    def twoSum(self, numbers, target):

        my_dict = {}

        for i in range(0, len(numbers)):
            complement = target - numbers[i]
            if complement in my_dict:
                return [i, my_dict[complement]]
            my_dict.update({numbers[i]: i})





    def twoSum2(self, numbers, target):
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

#
#
#
if __name__ == "__main__":
    numbers =[2,3,4]
    target = 6

    solution = Solution()
    k = solution.twoSum(numbers, target)

    print(k)





