import raylibpy as rl

class ShellStyle:
    def get_color(self, idx, i, j, highlight, sorted_indices):
        if idx in sorted_indices:
            return rl.GREEN
        elif idx == j:
            return rl.RED      # 비교 대상
        elif idx == i:
            return rl.BLUE     # 현재 삽입할 값
        elif abs(idx - j) % highlight == 0 and highlight > 1:
            return rl.VIOLET   # 같은 gap 간격 그룹 강조
        return rl.LIGHTGRAY