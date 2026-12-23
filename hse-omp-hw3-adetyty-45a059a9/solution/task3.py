class Heap:
    def __init__(self):
        self.data = []

    def push(self, value):
        self.data.append(value)
        index = len(self.data) - 1
        while index > 0:
            parent = (index - 1) // 2
            if self.data[parent] <= self.data[index]:
                break
            self.data[parent], self.data[index] = self.data[index], self.data[parent]
            index = parent

    def pop(self):
        if not self.data:
            raise IndexError("pop from empty heap")
        result = self.data[0]
        last = self.data.pop()
        if self.data:
            self.data[0] = last
            index = 0
            while True:
                left = 2 * index + 1
                right = 2 * index + 2
                smallest = index
                if left < len(self.data) and self.data[left] < self.data[smallest]:
                    smallest = left
                if right < len(self.data) and self.data[right] < self.data[smallest]:
                    smallest = right
                if smallest == index:
                    break
                self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
                index = smallest
        return result

    def __len__(self):
        return len(self.data)

    def __repr__(self):
        return f"Heap({self.data})"

    def __iter__(self):
        return HeapIterator(self.data)


class HeapIterator:
    def __init__(self, data):
        self.items = sorted(data)
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.items):
            raise StopIteration
        value = self.items[self.index]
        self.index += 1
        return value
