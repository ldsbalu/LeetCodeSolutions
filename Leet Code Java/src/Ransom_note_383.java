import java.util.Arrays;
import java.util.Collections;
import java.util.HashMap;
import java.util.Map;

public class Ransom_note_383 {

    public boolean canConstruct(String ransomNote, String magazine) {
        Map<Character, Integer> finalDic = new HashMap<>();

        for (char c : magazine.toCharArray()) {
            finalDic.put(c, finalDic.getOrDefault(c, 0) + 1);
        }

        for (char c : ransomNote.toCharArray()) {
            finalDic.put(c, finalDic.getOrDefault(c, 0) - 1);
            if (finalDic.get(c) < 0) {
                return false;
            }
        }

        return true;
    }




    public static void main(String[] args) {
        String ransomNote = "a";
        String magazine = "aa";

        
        Ransom_note_383 solution = new Ransom_note_383();
        boolean k = solution.canConstruct( ransomNote,  magazine);

        System.out.println(k);

    }
}


