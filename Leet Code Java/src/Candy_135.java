public class Candy_135 {
    public int candy(int[] ratings) {
        int n = ratings.length;
        int[] candy = new int[n];
        java.util.Arrays.fill(candy, 1);

        for (int i = 1; i < n; i++) {
            if (ratings[i] > ratings[i - 1]) {
                candy[i] = candy[i - 1] + 1;
            }
        }

        for (int i = n - 2; i >= 0; i--) {
            if (ratings[i] > ratings[i + 1]) {
                candy[i] = Math.max(candy[i], candy[i + 1] + 1);
            }
        }

        int total = 0;
        for (int c : candy) total += c;
        return total;
    }
    public static void main(String[] args) {

        int[] ratings = {1,0,2};
        Candy_135 solution = new Candy_135();
        int k = solution.candy(ratings);

        System.out.println(k);

    }
}
