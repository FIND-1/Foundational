"""第 7 章 · 数学函数。
用途：区分绝对值、取整与舍入，并观察指数、对数和平方根的含义。
运行：./.venv/Scripts/python.exe lessons/07-numbers/02_math_demo.py
"""

import math


# ── 1. 绝对值和向上取整 ────────────────────────────────────
# 格式：abs(数) -> 到零的距离。给整数返回整数，给复数返回模长。
change = -10
print(abs(change), abs(3 + 4j))  # 10 5.0
# 格式：math.ceil(实数) -> 大于等于它的最小整数。在数轴上向右找整数。
value = -3.5
print(math.ceil(4.1), math.ceil(value))  # 5 -3


# ── 2. 自然指数、浮点绝对值和向下取整 ───────────────────────
# 格式：math.exp(指数) -> e 的相应次方。自然常数 e 约为 2.71828。
print(math.exp(1))  # 2.718281828459045
# 格式：math.fabs(实数) -> float。对同一个整数，比较它和 abs 的返回类型。
print(abs(change), math.fabs(change))  # 10 10.0
# 格式：math.floor(实数) -> 小于等于它的最大整数。在数轴上向左找整数。
print(math.floor(4.9), math.floor(value))  # 4 -4


# ── 3. 用对数找回指数 ──────────────────────────────────────
# 格式：math.log(正数, 底数) -> 底数要升到几次方才能得到这个数。省略底数时用 e。
# 注意：math.e 是常数 e。因为 e 的一次方是 e，10 的二次方是 100，下面得到两个不同的指数。
print(math.log(math.e), math.log(100, 10))  # 1.0 2.0
# 格式：math.log10(正数) -> 以 10 为底的对数。
print(math.log10(100))  # 2.0


# ── 4. 找一组数据中的最大值和最小值 ────────────────────────
# 格式：max(序列)、min(序列) -> 原序列中最大、最小的元素。也可以直接给两个或更多数。
readings = [-3, 2, -1]
print(max(readings), min(readings))  # 2 -3
print(max(-3, 2), min(-3, 2))  # 2 -3
# 拓展：空序列没有最值，直接求会触发 ValueError。default 指定此时返回的备用值。
print(max([], default=None), min([], default=None))  # None None


# ── 5. 按符号拆分，再计算乘方 ──────────────────────────────
# 格式：math.modf(实数) -> (小数部分, 整数部分)。两项都是浮点数，都保留输入的符号。
print(math.modf(value))  # (-0.5, -3.0)
print(math.modf(3))  # (0.0, 3.0)
# 格式：pow(底数, 指数) -> 幂。底数非零时，负整数指数表示对应正整数次幂的倒数。
print(pow(2, 3), pow(2, -3))  # 8 0.125
# 拓展：pow(整数底数, 非负整数指数, 非零整数模数) 直接计算模幂。这里求 8 除以 5 的余数。
print(pow(2, 3, 5))  # 3


# ── 6. 舍入到指定位数与求平方根 ────────────────────────────
# 格式：round(数值) -> 最近的整数。恰在中点时选偶数，两次舍入可以朝不同方向。
print(round(2.5), round(3.5))  # 2 4
# 格式：round(数值, 位数) -> 舍入后的数值。这里保留两位小数。
print(round(113.0625, 2))  # 113.06
# 拓展：2.675 的二进制浮点近似值略小于十进制中点，按实际存储的值舍入。
print(round(2.675, 2))  # 2.67
# 格式：math.sqrt(非负实数) -> 非负浮点平方根。例如 3 的平方是 9。
print(math.sqrt(9), math.sqrt(0))  # 3.0 0.0
# 注意：负数没有实数平方根。捕获异常的语法见 ../01-basic-syntax/01_syntax_demo.py 第 7 节。
try:
    math.sqrt(-1)
except ValueError:
    print("负数没有实数平方根")  # 负数没有实数平方根
