class Solution(object):
    def canCompleteCircuit(self, gas, cost):
        """
        :type gas: List[int]
        :type cost: List[int]
        :rtype: int
        """
        total_gas = sum(gas)
        total_cost = sum(cost)
        if total_gas<total_cost:
            return -1

        tank = 0
        start = 0
        for i in range(0, len(gas)):
            tank += gas[i] - cost[i]
            if tank<0:
                start = i + 1
                tank = 0

        return start





if __name__ == "__main__":
    gas = [2,3,4]
    cost = [3,4,3]

    solution = Solution()
    k = solution.canCompleteCircuit(gas,cost)

    print(k)


