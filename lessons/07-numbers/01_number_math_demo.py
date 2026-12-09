"""第 7 章 · 数字引用、整除和数学函数。
用途：观察变量重新赋值、两种除法的结果类型、负数取整与小数拆分。
运行：./.venv/Scripts/python.exe lessons/07-numbers/01_number_math_demo.py
"""

import math


# ── 1. 数字不可变，变量可以重新赋值 ──
# 格式：变量名 = 数值。这里先让两个名字都指向整数 7。
price = 7
saved_price = price
# 注意：加法算出新的数值，赋值让 price 指向这个结果。saved_price 仍指向原来的数。
price = price + 1
print(price, saved_price)  # 8 7

# 格式：del 名字。删除 price 后，仍可以读取 saved_price。
del price
print(saved_price)  # 7


# ── 2. 整除与取整方向 ──
# 格式：被除数 / 除数 -> 商。两个整数相除也返回浮点数。
print(saved_price / 2)  # 3.5
# 注意：// 向下取整。只要被除数或除数有一个是浮点数，结果就是浮点数。
print(saved_price // 2, saved_price // 2.0)  # 3 3.0
print(7.0 // 2)  # 3.0

# 格式：math.ceil(实数) 向上取整，math.floor(实数) 向下取整，均返回整数。
# 注意：-3.5 在 -4 与 -3 之间，数轴上向上取 -3，向下取 -4。
value = -3.5
print(math.ceil(value), math.floor(value))  # -3 -4


# ── 3. 拆分小数与舍入 ──
# 格式：math.modf(实数) -> (小数部分, 整数部分)，两部分保留符号。
print(math.modf(value))  # (-0.5, -3.0)

# 格式：round(数) -> 整数。先找最近的整数，恰在两个整数中间时选偶数。
print(round(2.5), round(3.5))  # 2 4
