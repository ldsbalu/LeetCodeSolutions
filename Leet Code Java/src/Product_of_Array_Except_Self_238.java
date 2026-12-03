import java.util.Arrays;

class Product_of_Array_Except_Self_238 {
    public int[] productExceptSelf(int[] nums) {
        int n = nums.length;
        int[] answer = new int[n];
        answer[0] = 1;

        for (int i = 1; i < n; i++) {
            answer[i] = answer[i - 1] * nums[i - 1];  // answer holds left products
        }

        int r = 1;
        for (int i = n - 1; i >= 0; i--) {
            answer[i] *= r;   // step A
            r *= nums[i];     // step B
        }

        return answer;
    }
    public static void main(String[] args) {

        int[] nums = {3, 0, 6, 1, 5};
        Product_of_Array_Except_Self_238 solution = new Product_of_Array_Except_Self_238();
        int[] k = solution.productExceptSelf(nums);

        System.out.println(Arrays.toString(k));

    }
}