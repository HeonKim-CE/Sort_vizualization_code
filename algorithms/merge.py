 from visualizer.styles.merge import MergeStyle

class MergeSort:
    def __init__(self, data):
        self.data = data
        self.n = len(data)
        self.done = False
        self.stack = [(0, self.n - 1)]
        self.current_merge = None
        self.aux = data.copy()

    def step(self):
        if self.done:
            return

        if self.current_merge is None and self.stack:
            top = self.stack[-1]
            if len(top) == 2:  # 분할 작업
                left, right = self.stack.pop()
                if left < right:
                    mid = (left + right) // 2
                    self.stack.append((left, right, mid, left, mid + 1, left))  # 병합 작업
                    self.stack.append((mid + 1, right))
                    self.stack.append((left, mid))
                return

        if self.current_merge is None and not self.stack:
            self.done = True
            return

        if self.current_merge is None:
            # unpack merge task
            l, r, m, i, j, k = self.stack.pop()
            self.current_merge = [l, r, m, i, j, k]

        l, r, m, i, j, k = self.current_merge

        if i <= m and j <= r:
            if self.data[i] <= self.data[j]:
                self.aux[k] = self.data[i]
                i += 1
            else:
                self.aux[k] = self.data[j]
                j += 1
            k += 1
        elif i <= m:
            self.aux[k] = self.data[i]
            i += 1
            k += 1
        elif j <= r:
            self.aux[k] = self.data[j]
            j += 1
            k += 1
        else:
            # 복사 완료
            for t in range(l, r + 1):
                self.data[t] = self.aux[t]
            self.current_merge = None
            return

        self.current_merge = [l, r, m, i, j, k]

    def is_sorted(self):
        return self.done

    def get_state(self):
        if self.current_merge:
            l, r, m, i, j, k = self.current_merge
            return self.data, i, j, -1
        else:
            return self.data, -1, -1, -1

    def get_sorted_range(self):
        return list(range(self.n)) if self.done else []

    def get_style(self):
        return MergeStyle()
    