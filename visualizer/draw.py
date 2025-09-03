import raylibpy as rl

def draw_bars(sorter, width, height, bar_width):
    data, i, j, highlight = sorter.get_state()
    sorted_indices = set(sorter.get_sorted_range())
    style = sorter.get_style()

    for idx, val in enumerate(data):
        color = style.get_color(idx, i, j, highlight, sorted_indices)
        x = idx * bar_width
        y = height - val
        rl.draw_rectangle(x, y, bar_width - 2, val, color)
