from visualizer.styles.bubble import BubbleStyle

class BubbleSort:
    def __init__(self, data):
        self.data = data
        self.i = 0
        self.j = 0
        self.done = False

    def step(self):
        if self.done:
            return

        if self.i < len(self.data) - 1:
            if self.j < len(self.data) - self.i - 1:
                if self.data[self.j] > self.data[self.j + 1]:
                    self.data[self.j], self.data[self.j + 1] = self.data[self.j + 1], self.data[self.j]
                self.j += 1
            else:
                self.j = 0
                self.i += 1
        else:
            self.done = True

    def is_sorted(self):
        return self.done

    def get_state(self):
        return self.data, self.i, self.j, self.j + 1 if self.j + 1 < len(self.data) else -1

    def get_sorted_range(self):
        return list(range(len(self.data) - 1, len(self.data) - 1 - self.i, -1))

    def get_style(self):
        return BubbleStyle()
