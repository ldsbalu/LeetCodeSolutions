import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Substring_with_Concatenation_of_All_Words_30 {
    public List<Integer> findSubstring(String s, String[] words) {
        List<Integer> solution = new ArrayList<>();

        int n = s.length();
        int totalWords = words.length;
        int L = words[0].length();
        int substringLength = totalWords * L;

        if (substringLength > n) return solution;

        // Same as word_count_dict: how many times each word is needed.
        Map<String, Integer> need = new HashMap<>();
        for (String w : words) {
            need.put(w, need.getOrDefault(w, 0) + 1);
        }

        // Only offsets 0..L-1 are needed. Offset L repeats the cuts of offset 0.
        for (int offset = 0; offset < L; offset++) {
            int left = offset;                       // start of the window
            int count = 0;                           // words inside the window
            Map<String, Integer> window = new HashMap<>();

            // right + L <= n makes sure a full word fits at `right`.
            for (int right = offset; right + L <= n; right += L) {
                String word = s.substring(right, right + L);

                if (need.containsKey(word)) {
                    window.put(word, window.getOrDefault(word, 0) + 1);
                    count++;

                    // Too many copies of this word: shrink from the left.
                    while (window.get(word) > need.get(word)) {
                        String leftWord = s.substring(left, left + L);
                        window.put(leftWord, window.get(leftWord) - 1);
                        count--;
                        left += L;
                    }

                    // The window holds exactly totalWords valid words.
                    if (count == totalWords) {
                        solution.add(left);
                        // Slide forward by removing the leftmost word.
                        String leftWord = s.substring(left, left + L);
                        window.put(leftWord, window.get(leftWord) - 1);
                        count--;
                        left += L;
                    }
                } else {
                    // This chunk can't be part of any answer. Restart after it.
                    window.clear();
                    count = 0;
                    left = right + L;
                }
            }
        }

        return solution;

    }
    public static void main(String[] args) {
        String s = "barfoothefoobarman";
        String[] words = {"foo", "bar"};

        Substring_with_Concatenation_of_All_Words_30 solution = new Substring_with_Concatenation_of_All_Words_30();
        List<Integer> l = solution.findSubstring(s,words);
        System.out.println(l);



    }
}
