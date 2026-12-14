import java.util.Arrays;
import java.util.Map;
import java.util.HashMap;

public class WordPattern_290 {
    public boolean wordPattern(String pattern, String s) {

        String[] words = s.split(" ");

        if (words.length != pattern.length()) {
            return false;
        }

        Map<Character, String> letterToWord = new HashMap<>();
        Map<String, Character> wordToLetter = new HashMap<>();

        for (int i = 0; i < pattern.length(); i++) {
            char c = pattern.charAt(i);
            String w = words[i];

            if (letterToWord.containsKey(c) && !letterToWord.get(c).equals(w)) {
                return false;
            }

            if (wordToLetter.containsKey(w) && wordToLetter.get(w) != c) {
                return false;
            }

            letterToWord.put(c, w);
            wordToLetter.put(w, c);
        }

        return true;
    }


    public static void main(String[] args) {

        String s ="dog cat cat dog";
        String pattern ="abba";
        WordPattern_290 solution = new WordPattern_290();
        String k = String.valueOf(solution.wordPattern(s, pattern));

        System.out.println(k);

    }
}


