import random


class RandomizedSet(object):

    def __init__(self):
        self.nums = []
        self.pos = {}

    def insert(self, val):
        if val in self.pos:
            return False
        self.pos[val] = len(self.nums)
        self.nums.append(val)
        return True

    def remove(self, val):
        """
        :type val: int
        :rtype: bool
        """
        if val not in self.pos:
            return False

        idx = self.pos[val]  # where val lives
        last = self.nums[-1]  # the last element
        self.nums[idx] = last  # move last into val's slot
        self.pos[last] = idx  # update last's new index
        self.nums.pop()  # drop the last slot
        del self.pos[val]  # forget val
        return True



    def getRandom(self):
        """
        :rtype: int
        """
        return random.choice(self.nums)

# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()


if __name__ == "__main__":
    ops  = ["RandomizedSet", "insert", "remove", "insert", "getRandom", "remove", "insert", "getRandom"]
    args = [[], [1], [2], [2], [], [1], [2], []]

    obj = RandomizedSet()
    out = [None]
    for op, arg in zip(ops[1:], args[1:]):
        out.append(getattr(obj, op)(*arg))
    print(out)

