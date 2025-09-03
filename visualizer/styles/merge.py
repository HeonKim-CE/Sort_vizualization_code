import raylibpy as rl

class MergeStyle:
    def get_color(self, idx, i, j, highlight, sorted_indices):
        if idx in sorted_indices:
            return rl.GREEN  # 정렬 완료
        elif idx == i:
            return rl.BLUE   # 왼쪽 포인터
        elif idx == j:
            return rl.RED    # 오른쪽 포인터
        return rl.LIGHTGRAY
