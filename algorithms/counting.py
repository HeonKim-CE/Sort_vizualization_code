from visualizer.styles.counting import CountingStyle

class CountingSort:
    def __init__(self, data):
        self.data = data
        self.max_val = max(data)
        self.count = [0] * (self.max_val + 1)
        self.output = [0] * len(data)
        self.i = 0
        self.j = 0
        self.phase = 'count'
        self.done = False

    def step(self):
        if self.done:
            return

        if self.phase == 'count':
            if self.i < len(self.data):
                self.count[self.data[self.i]] += 1
                self.i += 1
            else:
                self.i = 1
                self.phase = 'accumulate'

        elif self.phase == 'accumulate':
            if self.i <= self.max_val:
                self.count[self.i] += self.count[self.i - 1]
                self.i += 1
            else:
                self.i = len(self.data) - 1
                self.phase = 'output'

        elif self.phase == 'output':
            if self.i >= 0:
                val = self.data[self.i]
                index = self.count[val] - 1
                self.output[index] = val
                self.count[val] -= 1
                self.i -= 1
            else:
                for idx in range(len(self.data)):
                    self.data[idx] = self.output[idx]
                self.done = True

    def is_sorted(self):
        return self.done

    def get_state(self):
        return self.data, self.i, self.j, -1

    def get_sorted_range(self):
        return list(range(len(self.data))) if self.done else []

    def get_style(self):
        return CountingStyle()
