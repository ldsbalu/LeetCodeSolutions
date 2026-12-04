import java.util.Arrays;
import java.util.Collections;
import java.util.HashMap;
import java.util.Map;

public class maxFrequencyElements_3005 {
    public int maxFrequencyElements1(int[] nums) {
        int maxFrequency = 0;
        Map<Integer, Integer> myMap = new HashMap<>();

        for (int i = 0; i < nums.length; i++) {
            myMap.put(nums[i], myMap.getOrDefault(nums[i], 0) + 1);

            if (maxFrequency < myMap.get(nums[i])) {
                maxFrequency = myMap.get(nums[i]);
            }
        }

        int total = 0;
        for (int count : myMap.values()) {
            if (count == maxFrequency) {
                total += count;
            }
        }
        return total;
    }
    /*import java.util.Arrays;

class Solution {
    public int hIndex(int[] citations) {
        Arrays.sort(citations);
        int n = citations.length;
        int h = 0;
        for (int i = 0; i < n; i++) {
            int papers = i + 1;
            if (papers <= citations[n - 1 - i]) {
                h = papers;
            }
        }
        return h;
    }

}*/
    public int maxFrequencyElements(int[] nums) {
        int[] freq = new int[101];
        int maxFrequency = 0;

        for (int x : nums) {
            freq[x]++;
            maxFrequency = Math.max(maxFrequency, freq[x]);
        }

        int total = 0;
        for (int count : freq) {
            if (count == maxFrequency) {
                total += count;
            }
        }
        return total;
    }


    public static void main(String[] args) {

        int[] nums = {3, 0, 6, 1, 5};
        maxFrequencyElements_3005 solution = new maxFrequencyElements_3005();
        int k = solution.maxFrequencyElements(nums);

        System.out.println(k);

    }
}


