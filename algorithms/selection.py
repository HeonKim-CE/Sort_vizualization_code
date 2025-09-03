from visualizer.styles.selection import SelectionStyle

class SelectionSort:
    def __init__(self, data):
        self.data = data
        self.i = 0
        self.j = 1
        self.min_index = 0
        self.done = False

    def step(self):
        if self.done:
            return

        if self.i < len(self.data) - 1:
            if self.j < len(self.data):
                if self.data[self.j] < self.data[self.min_index]:
                    self.min_index = self.j
                self.j += 1
            else:
                self.data[self.i], self.data[self.min_index] = self.data[self.min_index], self.data[self.i]
                self.i += 1
                self.min_index = self.i
                self.j = self.i + 1
        else:
            self.done = True

    def is_sorted(self):
        return self.done

    def get_state(self):
        return self.data, self.i, self.j, self.min_index

    def get_sorted_range(self):
        return list(range(self.i))

    def get_style(self):
        return SelectionStyle()
