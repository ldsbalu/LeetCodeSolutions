from collections import Counter


class Solution(object):
    def findSubstring(self, s, words):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """

        n = len(s)
        totalWords = len(words)
        L = len(words[0])
        substringLength = totalWords * L
        solution = []

        if substringLength > n:
            return solution

        need = Counter(words)  # same as your word_count_dict

        # Only offsets 0..L-1 are needed. Offset L repeats the cuts of offset 0.
        for offset in range(L):
            left = offset  # start of the current window
            window = {}  # counts of words inside the window
            count = 0  # number of words inside the window

            # The right pointer jumps one word at a time. The stop value
            # n - L + 1 makes sure a full word still fits at `right`.
            for right in range(offset, n - L + 1, L):
                word = s[right:right + L]

                if word in need:
                    window[word] = window.get(word, 0) + 1
                    count += 1

                    # Too many copies of this word: shrink from the left
                    # until the count is allowed again. This replaces your
                    # full reset, so valid words are not thrown away.
                    while window[word] > need[word]:
                        leftWord = s[left:left + L]
                        window[leftWord] -= 1
                        count -= 1
                        left += L

                    # The window holds exactly totalWords valid words.
                    if count == totalWords:
                        solution.append(left)
                        # Slide forward by removing the leftmost word,
                        # so the next window can be tested.
                        leftWord = s[left:left + L]
                        window[leftWord] -= 1
                        count -= 1
                        left += L
                else:
                    # This chunk can't be part of any answer. Clear the
                    # window and restart just after it.
                    window.clear()
                    count = 0
                    left = right + L

        return solution











if __name__ == "__main__":
    s = "barfoothefoobarman"
    words = ["foo", "bar"]

    solution = Solution()
    k = solution.findSubstring(s, words)

    print(k)

