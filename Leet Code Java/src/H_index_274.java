import java.util.Arrays;
import java.util.Collections;

public class H_index_274 {
    public int hIndex(Integer[] citations) {
        Arrays.sort(citations, Collections.reverseOrder());
        int h =0;
        for (int i = 0; i<=citations.length ; i++){
            if (i+1<= citations[i]){
                h = i+1;
            }else{
                return h;

            }

        }
        return h;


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


    public static void main(String[] args) {

        Integer[] citations = {3, 0, 6, 1, 5};
        H_index_274 solution = new H_index_274();
        int k = solution.hIndex(citations);

        System.out.println(k);

    }
}


