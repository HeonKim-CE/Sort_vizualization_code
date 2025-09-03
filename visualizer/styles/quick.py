import raylibpy as rl

class QuickStyle:
    def get_color(self, idx, i, j, pivot, sorted_indices):
        if idx in sorted_indices:
            return rl.GREEN
        elif idx == pivot:
            return rl.YELLOW
        elif idx == i:
            return rl.RED
        elif idx == j:
            return rl.BLUE
        else:
            return rl.LIGHTGRAY
