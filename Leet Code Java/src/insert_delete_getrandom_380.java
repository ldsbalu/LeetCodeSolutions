import java.util.*;

class RandomizedSet {
    private List<Integer> nums;
    private Map<Integer, Integer> pos;
    private Random rand;

    public RandomizedSet() {
        nums = new ArrayList<>();
        pos = new HashMap<>();
        rand = new Random();
    }

    public boolean insert(int val) {
        if (pos.containsKey(val)) return false;
        pos.put(val, nums.size());
        nums.add(val);
        return true;
    }

    public boolean remove(int val) {
        if (!pos.containsKey(val)) return false;

        int idx = pos.get(val);
        int last = nums.get(nums.size() - 1);

        nums.set(idx, last);
        pos.put(last, idx);
        nums.remove(nums.size() - 1);
        pos.remove(val);
        return true;
    }

    public int getRandom() {
        return nums.get(rand.nextInt(nums.size()));
    }
    public static void main(String[] args) {
        RandomizedSet rs = new RandomizedSet();

        List<Object> out = new ArrayList<>();
        out.add(null);                 // constructor
        out.add(rs.insert(1));         // true
        out.add(rs.remove(2));         // false
        out.add(rs.insert(2));         // true
        out.add(rs.getRandom());       // 1 or 2
        out.add(rs.remove(1));         // true
        out.add(rs.insert(2));         // false
        out.add(rs.getRandom());       // 2

        System.out.println(out);
    }
}