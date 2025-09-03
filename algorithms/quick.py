from visualizer.styles.quick import QuickStyle

class QuickSort:
    def __init__(self, data):
        self.data = data
        self.stack = [(0, len(data) - 1)]  # 분할 스택
        self.i = 0
        self.j = 0
        self.pivot = 0
        self.phase = 'partition'
        self.done = False
        self.current = None  # 현재 처리 중인 (low, high)

    def step(self):
        if self.done:
            return

        if self.current is None and self.stack:
            low, high = self.stack.pop()
            if low < high:
                self.i = low
                self.j = low
                self.pivot = high
                self.current = (low, high)
                self.phase = 'partition'
            elif not self.stack:
                self.done = True

        elif self.phase == 'partition':
            if self.j < self.pivot:
                if self.data[self.j] < self.data[self.pivot]:
                    self.data[self.i], self.data[self.j] = self.data[self.j], self.data[self.i]
                    self.i += 1
                self.j += 1
            else:
                self.data[self.i], self.data[self.pivot] = self.data[self.pivot], self.data[self.i]
                low, high = self.current
                self.stack.append((low, self.i - 1))
                self.stack.append((self.i + 1, high))
                self.current = None
                if not self.stack:
                    self.done = True

    def is_sorted(self):
        return self.done

    def get_state(self):
        return self.data, self.i, self.j, self.pivot

    def get_sorted_range(self):
        return list(range(len(self.data))) if self.done else []

    def get_style(self):
        return QuickStyle()
