import raylibpy as rl

class BubbleStyle:
    def get_color(self, idx, i, j, highlight, sorted_indices):
        if idx in sorted_indices:
            return rl.GREEN
        elif idx == highlight:
            return rl.YELLOW
        elif idx == j:
            return rl.BLUE
        return rl.LIGHTGRAY
