from collections import Counter


class Solution(object):
    def maxFrequencyElements(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # max_frequency = 0
        # my_dict = {}
        # for i in range(0, len(nums)):
        #     if nums[i] not in my_dict:
        #             my_dict.update({nums[i]: 1})
        #
        #     else:
        #         my_dict[nums[i]] = my_dict[nums[i]]  + 1
        #     if max_frequency < my_dict[nums[i]]:
        #         max_frequency = my_dict[nums[i]]
        # total = 0
        # for count in my_dict.values(): #{1: 2, 2: 2, 3: 1, 4: 1}
        #     if count >= max_frequency:
        #         total+=max_frequency
        # return total

        # max_frequency = 0
        # my_dict = {}
        # for i in nums:
        #     my_dict[i] = my_dict.get(i, 0) + 1
        #     max_frequency = max(max_frequency, my_dict[i])
        #
        # total = 0
        # for count in my_dict.values():
        #     if count == max_frequency:
        #         total += count
        # return total

        freq_counter = Counter(nums)

        max_frequency = max(freq_counter.values())

        max_freq_elements = [num for num, freq in freq_counter.items() if freq == max_frequency]

        total_frequency = max_frequency * len(max_freq_elements)

        return total_frequency

if __name__ == "__main__":
    nums = [1,2,2,3,1,4]

    solution = Solution()
    k = solution.maxFrequencyElements(nums)

    print(k)