"""第 7 章练习（分「基础练习」与「进阶练习」两层）。"""

import math
import random


# 基础题 1：分别向上、向下取整，并把原数拆成带符号的小数和整数部分。
# parts 按“小数部分、整数部分”存为两个 float 的元组，拆分方式自选。
temperature = -4.75
upper_degree = ...
lower_degree = ...
parts = ...

# 基础题 2：仪表把两次读数分别舍入到最近的整数。遇到中点时按 Python 的规则处理。
first_reading, second_reading = 6.5, 7.5
rounded_first = ...
rounded_second = ...

# 基础题 3：用 randrange 从给定范围抽取整数，遵守步长并排除终点。
start, stop, step = 3, 15, 3
draw = ...

# 基础题 4：把给定角度转换为弧度。
angle_degrees = 180
angle_radians = ...


# 进阶题：需了解 def、return 和参数。求两点间的直线距离，支持负坐标。
def distance_between(x1, y1, x2, y2):
    """返回平面两点间的距离。"""
    raise NotImplementedError("练习待完成")
