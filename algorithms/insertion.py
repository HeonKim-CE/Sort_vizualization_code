from visualizer.styles.insertion import InsertionStyle

class InsertionSort:
    def __init__(self, data):
        self.data = data
        self.i = 1
        self.j = 0
        self.key = self.data[1]
        self.done = False
        self.phase = 'compare'  # or 'shift'

    def step(self):
        if self.done:
            return

        if self.i >= len(self.data):
            self.done = True
            return

        if self.phase == 'compare':
            if self.j >= 0 and self.data[self.j] > self.key:
                self.phase = 'shift'
            else:
                self.data[self.j + 1] = self.key
                self.i += 1
                if self.i < len(self.data):
                    self.key = self.data[self.i]
                    self.j = self.i - 1
                    self.phase = 'compare'
        elif self.phase == 'shift':
            self.data[self.j + 1] = self.data[self.j]
            self.j -= 1
            self.phase = 'compare'

    def is_sorted(self):
        return self.done

    def get_state(self):
        return self.data, self.i, self.j, -1

    def get_sorted_range(self):
        return list(range(len(self.data))) if self.done else []

    def get_style(self):
        return InsertionStyle()
