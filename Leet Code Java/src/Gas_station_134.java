public class Gas_station_134 {
    public int canCompleteCircuit(int[] gas, int[] cost) {
        int totalGas = 0, totalCost = 0;
        for (int i = 0; i < gas.length; i++) {
            totalGas += gas[i];
            totalCost += cost[i];
        }
        if (totalGas < totalCost) return -1;

        int tank = 0, start = 0;
        for (int i = 0; i < gas.length; i++) {
            tank += gas[i] - cost[i];
            if (tank < 0) {
                start = i + 1;
                tank = 0;
            }
        }
        return start;

    }
    public static void main(String[] args) {

        int[] gas = {3, 0, 6, 1, 5};
        int[] cost = {3, 0, 6, 1, 5};
        Gas_station_134 solution = new Gas_station_134();
        int k = solution.canCompleteCircuit(gas, cost);

        System.out.println(k);

    }
}
