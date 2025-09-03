import raylibpy as rl

class SelectionStyle:
    def get_color(self, idx, i, j, highlight, sorted_indices):
        if idx in sorted_indices:
            return rl.GREEN
        elif idx == highlight:
            return rl.YELLOW
        elif idx == j:
            return rl.BLUE
        elif idx == i:
            return rl.RED
        return rl.LIGHTGRAY
