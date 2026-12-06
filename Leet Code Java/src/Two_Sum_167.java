import java.util.Arrays;

public class Two_Sum_167 {
    public int[] twoSum(int[] numbers, int target) {

        int left = 0;
        int right = numbers.length - 1;

        while (left < right) {
            int sum = numbers[left] + numbers[right];

            if (sum > target) {
                right--;
            } else if (sum < target) {
                left++;
            } else {
                return new int[] { left + 1, right + 1 };
            }
        }

        return new int[] { -1, -1 };
    }


    public static void main(String[] args) {
        int[] nums = {2,3,4};
        int k = 6;

        Two_Sum_167 solution = new Two_Sum_167();
        int[] l = solution.twoSum(nums, k);
        System.out.println(Arrays.toString(l));





    }

}
