class FenwickTree:
    def __init__(self, arr):
        self.arr = arr[:]
        self.n = len(arr)
        self.bit = [0] * (self.n + 1)

        # Build Fenwick Tree
        for i in range(1, self.n + 1):
            self.bit[i] += self.arr[i - 1]

            parent = i + (i & -i)

            if parent <= self.n:
                self.bit[parent] += self.bit[i]

    def update(self, index, value):
        delta = value - self.arr[index]
        self.arr[index] = value

        i = index + 1

        while i <= self.n:
            self.bit[i] += delta
            i += i & -i

    def prefix_sum(self, index):
        result = 0
        i = index + 1

        while i > 0:
            result += self.bit[i]
            i -= i & -i

        return result

    def sum_range(self, left, right):
        return (
            self.prefix_sum(right)
            - self.prefix_sum(left - 1)
        )


arr = [2, 1, 3, 4, 5]
ft = FenwickTree(arr)

print(ft.sum_range(1, 3))  # 8

ft.update(2, 6)
print(ft.sum_range(0, 4))  # 18

ft.update(4, 1)
print(ft.sum_range(2, 4))  # 11

print("Fenwick Tree:", ft.bit)
