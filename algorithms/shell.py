from visualizer.styles.shell import ShellStyle

class ShellSort:
    def __init__(self, data):
        self.data = data
        self.n = len(data)
        self.gaps = self._generate_gaps(self.n)
        self.gap_index = 0
        self.i = self.gaps[0] if self.gaps else self.n
        self.j = self.i
        self.done = False

    def _generate_gaps(self, n):
        gaps = []
        gap = n // 2
        while gap > 0:
            gaps.append(gap)
            gap //= 2
        return gaps

    def step(self):
        if self.done:
            return

        if self.gap_index >= len(self.gaps):
            self.done = True
            return

        gap = self.gaps[self.gap_index]

        if self.i < self.n:
            temp = self.data[self.i]
            self.j = self.i
            while self.j >= gap and self.data[self.j - gap] > temp:
                self.data[self.j] = self.data[self.j - gap]
                self.j -= gap
            self.data[self.j] = temp
            self.i += 1
        else:
            self.gap_index += 1
            if self.gap_index < len(self.gaps):
                self.i = self.gaps[self.gap_index]

    def is_sorted(self):
        return self.done

    def get_state(self):
        gap = self.gaps[self.gap_index] if self.gap_index < len(self.gaps) else -1
        return self.data, self.i, self.j, gap

    def get_sorted_range(self):
        return list(range(self.n)) if self.done else []

    def get_style(self):
        return ShellStyle()