import raylibpy as rl

class RadixStyle:
    def get_color(self, idx, i, j, exp, sorted_indices):
        if idx in sorted_indices:
            return rl.GREEN
        elif idx == i:
            return rl.BLUE
        elif exp > 0:
            digit = (idx // exp) % 10
            color_table = [rl.LIGHTGRAY, rl.ORANGE, rl.MAROON, rl.VIOLET,
                           rl.DARKBLUE, rl.LIME, rl.BEIGE, rl.DARKPURPLE,
                           rl.GOLD, rl.BROWN]
            return color_table[digit]
        else:
            return rl.LIGHTGRAY
