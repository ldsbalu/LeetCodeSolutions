import java.util.Arrays;
import java.util.HashMap;
public class Longest_Substring_Without_Repeating_Characters_3 {
    public int lengthOfLongestSubstring(String s) {
        int left = 0;
        int best_length = 0;
        HashMap<Character, Integer> substring_dict = new HashMap<>();
        for (int right = 0; right < s.length(); right++) {
            if (substring_dict.containsKey(s.charAt(right))){
                //left = Math.max(left, substring_dict[s[right]] + 1 );
                left = Math.max(left, substring_dict.get(s.charAt(right)) + 1);
            }
            //substring_dict[s[right]] = right;
            substring_dict.put(s.charAt(right), right);
            best_length = Math.max(best_length, right - left + 1);

        }
        return best_length;

    }


    public static void main(String[] args) {

        String s = "abba";
        Longest_Substring_Without_Repeating_Characters_3 solution = new Longest_Substring_Without_Repeating_Characters_3();
        int k = solution.lengthOfLongestSubstring(s);

        System.out.println("Max length of substring: " + k);

    }
}
