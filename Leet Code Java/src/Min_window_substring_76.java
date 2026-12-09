import java.util.List;

public class Min_window_substring_76 {
    public String minWindow(String s, String t) {
        int[] requiredCounts = new int[128];
        for (char c : t.toCharArray()) {
            requiredCounts[c]++;
        }
        int totalRequired = t.length();
        int matchedCount = 0;
        int[] windowCounts = new int[128];

        int bestLength = Integer.MAX_VALUE;
        int bestStart = 0;
        int left = 0;

        for (int right = 0; right < s.length(); right++) {
            char incomingChar = s.charAt(right);
            windowCounts[incomingChar]++;

            if (requiredCounts[incomingChar] > 0
                    && windowCounts[incomingChar] <= requiredCounts[incomingChar]) {
                matchedCount++;
            }

            while (matchedCount == totalRequired) {
                int currentLength = right - left + 1;
                if (currentLength < bestLength) {
                    bestLength = currentLength;
                    bestStart = left;
                }

                char outgoingChar = s.charAt(left);
                windowCounts[outgoingChar]--;
                if (requiredCounts[outgoingChar] > 0
                        && windowCounts[outgoingChar] < requiredCounts[outgoingChar]) {
                    matchedCount--;
                }
                left++;
            }
        }

        return bestLength == Integer.MAX_VALUE
                ? ""
                : s.substring(bestStart, bestStart + bestLength);
    }
    public static void main(String[] args) {
        String s ="ADOBECODEBANC";
        String t = "ABC";

        Min_window_substring_76 solution = new Min_window_substring_76();
        String l = solution.minWindow(s,t);
        System.out.println(l);



    }
}
