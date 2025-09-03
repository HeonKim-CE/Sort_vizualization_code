from visualizer.styles.heap import HeapStyle

class HeapSort:
    def __init__(self, data):
        self.data = data
        self.n = len(data)
        self.i = self.n // 2 - 1  # heapify 시작 위치
        self.end = self.n - 1
        self.phase = 'heapify'
        self.heapify_index = None
        self.done = False

    def step(self):
        if self.done:
            return

        if self.phase == 'heapify':
            if self.i >= 0:
                self.heapify_index = self.i
                self._heapify(self.n, self.i)
                self.i -= 1
            else:
                self.phase = 'sort'
                self.i = self.end

        elif self.phase == 'sort':
            if self.i > 0:
                self.data[0], self.data[self.i] = self.data[self.i], self.data[0]
                self.heapify_index = 0
                self._heapify(self.i, 0)
                self.i -= 1
            elif self.i == 0:
                self.data[0], self.data[self.i] = self.data[self.i], self.data[0]
                self.done = True

    def _heapify(self, n, i):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2

        if l < n and self.data[l] > self.data[largest]:
            largest = l
        if r < n and self.data[r] > self.data[largest]:
            largest = r

        if largest != i:
            self.data[i], self.data[largest] = self.data[largest], self.data[i]
            self._heapify(n, largest)  # 🔧 재귀 호출로 완전한 힙 정렬 수행

    def is_sorted(self):
        return self.done

    def get_state(self):
        return self.data, self.i, self.heapify_index, -1

    def get_sorted_range(self):
        return list(range(self.i + 1, self.n)) if self.phase == 'sort' or self.done else []

    def get_style(self):
        return HeapStyle()
