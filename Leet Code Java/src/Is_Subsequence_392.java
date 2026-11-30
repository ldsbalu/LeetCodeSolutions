public class Is_Subsequence_392 {
    public boolean isSubsequence(String s, String t) {
        int i = 0;
        for (int j = 0; j < t.length(); j++) {
            if (i < s.length() && t.charAt(j) == s.charAt(i)) i++;
            if (i == s.length()) break;
        }
        return i == s.length();
    }
    public static void main(String[] args) {

        String s = "abc";
        String t = "ahbgdc";
        Is_Subsequence_392 solution = new Is_Subsequence_392();
        boolean k = solution.isSubsequence(s,t);

        System.out.println(k);

    }
}
