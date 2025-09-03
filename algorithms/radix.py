from visualizer.styles.radix import RadixStyle

class RadixSort:
    def __init__(self, data):
        self.data = data
        self.max_val = max(data)
        self.exp = 1  # 현재 자리수 (1의 자리부터 시작)
        self.output = [0] * len(data)
        self.count = [0] * 10  # 0~9 자리수 카운트
        self.i = 0
        self.phase = 'count'  # 'count' → 'accumulate' → 'output'
        self.done = False

    def step(self):
        if self.done:
            return

        if self.phase == 'count':
            if self.i < len(self.data):
                idx = (self.data[self.i] // self.exp) % 10
                self.count[idx] += 1
                self.i += 1
            else:
                self.i = 1
                self.phase = 'accumulate'

        elif self.phase == 'accumulate':
            if self.i < 10:
                self.count[self.i] += self.count[self.i - 1]
                self.i += 1
            else:
                self.i = len(self.data) - 1
                self.phase = 'output'

        elif self.phase == 'output':
            if self.i >= 0:
                idx = (self.data[self.i] // self.exp) % 10
                self.count[idx] -= 1
                self.output[self.count[idx]] = self.data[self.i]
                self.i -= 1
            else:
                for j in range(len(self.data)):
                    self.data[j] = self.output[j]
                self.exp *= 10
                if self.exp > self.max_val:
                    self.done = True
                else:
                    self.count = [0] * 10
                    self.output = [0] * len(self.data)
                    self.i = 0
                    self.phase = 'count'

    def is_sorted(self):
        return self.done

    def get_state(self):
        return self.data, self.i, -1, self.exp  # highlight = exp

    def get_sorted_range(self):
        return list(range(len(self.data))) if self.done else []

    def get_style(self):
        return RadixStyle()
