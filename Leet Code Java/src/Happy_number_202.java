import java.util.Arrays;
import java.util.HashSet;
import java.util.Set;

public class Happy_number_202 {
    public boolean isHappy(int n) {

        Set<Integer> seen = new HashSet<>();

        while (n != 1 && !seen.contains(n)) {
            seen.add(n);

            int total = 0;
            while (n > 0) {
                int digit = n % 10;
                total += digit * digit;
                n = n / 10;
            }
            n = total;
        }

        return n == 1;
    }

    public static void main(String[] args) {
        int k = 6;

        Happy_number_202 solution = new Happy_number_202();
        boolean l = solution.isHappy(k);
        System.out.println(l); // Output: [1, 3]
    }
}
