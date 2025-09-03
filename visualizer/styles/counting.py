import raylibpy as rl

class CountingStyle:
    def get_color(self, idx, i, j, highlight, sorted_indices):
        if idx in sorted_indices:
            return rl.GREEN
        elif idx == i:
            return rl.BLUE
        else:
            return rl.LIGHTGRAY
