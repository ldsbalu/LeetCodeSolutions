import java.util.HashMap;
import java.util.Map;

class isomorphic_strings_205 {
    public boolean isIsomorphic(String s, String t) {
        Map<Character, Character> map = new HashMap<>();

        for (int i = 0; i < s.length(); i++) {
            char sChar = s.charAt(i);
            char tChar = t.charAt(i);

            if (!map.containsKey(sChar)) {
                if (map.containsValue(tChar)) {
                    return false;
                }
                map.put(sChar, tChar);
            } else {
                if (map.get(sChar) != tChar) {
                    return false;
                }
            }
        }
        return true;

    }
    public static void main(String[] args) {

        String s = "add";
        String t = "elg";
        isomorphic_strings_205 solution = new isomorphic_strings_205();
        boolean k = solution.isIsomorphic(s,t);

        System.out.println(k);

    }
}
