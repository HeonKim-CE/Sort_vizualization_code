import raylibpy as rl
import random

from algorithms.selection import SelectionSort
from algorithms.bubble import BubbleSort
from algorithms.insertion import InsertionSort
from algorithms.heap import HeapSort
from algorithms.merge import MergeSort
from algorithms.shell import ShellSort
from algorithms.counting import CountingSort
from algorithms.radix import RadixSort
from algorithms.quick import QuickSort
from visualizer.draw import draw_bars

WIDTH, HEIGHT = 800, 600
NUM_BARS = 50
BAR_WIDTH = WIDTH // NUM_BARS
#values = [random.randint(10, HEIGHT - 50) for _ in range(NUM_BARS)]
values = [random.randint(0, 100) for _ in range(NUM_BARS)]

sorter = SelectionSort(values)
values = sorter.data

rl.init_window(WIDTH, HEIGHT, b"Sort Visualization")
rl.set_target_fps(60)

frame = 0
DELAY = 5

while not rl.window_should_close():
    rl.begin_drawing()
    rl.clear_background(rl.RAYWHITE)

    draw_bars(sorter, WIDTH, HEIGHT, BAR_WIDTH)

    if not sorter.is_sorted() and frame % DELAY == 0:
        sorter.step()
    frame += 1

    rl.end_drawing()

rl.close_window()