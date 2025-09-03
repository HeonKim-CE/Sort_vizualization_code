import raylibpy as rl

class HeapStyle:
    def get_color(self, idx, i, j, highlight, sorted_indices):
        if idx in sorted_indices:
            return rl.GREEN
        elif idx == j:
            return rl.RED  # 현재 heapify 대상
        elif idx == i:
            return rl.BLUE  # root 위치
        return rl.LIGHTGRAY
