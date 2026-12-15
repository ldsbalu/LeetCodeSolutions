

class Solution(object):
    def wordPattern(self, pattern, s):
        """
        :type pattern: str
        :type s: str
        :rtype: bool
        """
        # words = s.split()
        # if len(words) != len(pattern):
        #     return False
        #
        # letter_to_word = {}
        # word_to_letter = {}
        #
        # for c, w in zip(pattern, words):
        #     if c in letter_to_word and letter_to_word[c] != w:
        #         return False
        #     if w in word_to_letter and word_to_letter[w] != c:
        #         return False
        #     letter_to_word[c] = w
        #     word_to_letter[w] = c
        #
        # return True

        words = s.split()
        a = list(map(pattern.index, pattern))
        b = list(map(words.index, words))
        print(a,b)
        return a==b


if __name__ == "__main__":
    pattern = "abba"
    s = "dog cat cat fish"

    solution = Solution()
    k = solution.wordPattern(pattern,s)

    print(k)