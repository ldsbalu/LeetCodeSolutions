from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        required_counts = Counter(t)
        total_required = len(t)
        matched_count = 0
        window_counts = {}

        required_length = float('inf')
        best_start = 0
        left = 0

        for right in range(len(s)):
            incoming_char = s[right]
           #
           #  if current_letter not in window:
           #      window[incoming_char] = 1
           #  else:
           #      window[incoming_char] += 1

            window_counts[incoming_char] = window_counts.get(incoming_char, 0) + 1

            if (incoming_char in required_counts
                    and window_counts[incoming_char] <= required_counts[incoming_char]):
                matched_count += 1

            while matched_count == total_required:
                current_length = right - left + 1
                if current_length < required_length:
                    required_length = current_length
                    best_start = left

                outgoing_char = s[left]
                window_counts[outgoing_char] -= 1
                if (outgoing_char in required_counts
                        and window_counts[outgoing_char] < required_counts[outgoing_char]):
                    matched_count -= 1
                left += 1

        if required_length == float('inf'):
            return ""
        return s[best_start:best_start + required_length]

                






    



if __name__ == "__main__":
    s = "ADOBECODEBANC"
    t = "ABC"

    solution = Solution()
    k = solution.minWindow(s, t)

    print(k)