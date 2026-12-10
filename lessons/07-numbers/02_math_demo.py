"""第 7 章 · 数学函数。
用途：区分绝对值、取整与舍入，并观察指数、对数和平方根的含义。
运行：./.venv/Scripts/python.exe lessons/07-numbers/02_math_demo.py
"""

import cmath
import math


# ── 1. 绝对值和向上取整 ────────────────────────────────────
# 格式：abs(数) -> 到零的距离。给整数返回整数，给复数返回模长。
# 模长通用计算公式：|a + bi| = √(a² + b²)。例如 3 + 4i 的模长是 5。
change = -10
print('abs：', abs(change), abs(3 + 4j))  # abs： 10 5.0

# 格式：math.ceil(实数) -> 大于等于它的最小整数。在数轴上向右找整数。
value = -3.5
print('math.ceil：', math.ceil(4.1), math.ceil(value))  # math.ceil： 5 -3


# ── 2. 自然指数、浮点绝对值和向下取整 ───────────────────────
# 格式：math.exp(指数) -> e的 指数次 次幂(ex)。自然常数 e 约为 2.71828。
print('math.exp：', math.exp(1))  # math.exp： 2.718281828459045
# 等价于 math.e ** 1，下面的结果是一样的。
print('math.e 的幂：', math.e ** 1)  # math.e 的幂： 2.718281828459045

# 格式：math.fabs(实数) -> 以浮点数形式返回数字的绝对值，如math.fabs(-10) 返回10.0 。
print('abs 与 math.fabs：', abs(change), math.fabs(change))  # abs 与 math.fabs： 10 10.0

# 格式：math.floor(实数) -> 小于等于它的最大整数。在数轴上向左找整数。
print('math.floor：', math.floor(4.9), math.floor(value))  # math.floor： 4 -4


# ── 3. 用对数找回指数 ──────────────────────────────────────
# 格式：math.log(正数, 底数) -> 底数要升到几次方才能得到这个数。省略底数时用 e。
# 注意：math.e 是常数 e。因为 e 的一次方是 e，10 的二次方是 100，下面得到两个不同的指数。
print('math.log：', math.log(math.e), math.log(100, 10))  # math.log： 1.0 2.0

# 格式：math.log10(正数) -> 以 10 为底的对数。
print('math.log10：', math.log10(100))  # math.log10： 2.0


# ── 4. 找一组数据中的最大值和最小值 ────────────────────────
# 格式：max(序列)、min(序列) -> 原序列中最大、最小的元素。也可以直接给两个或更多数。
readings = [-3, 2, -1]
print('序列最值：', max(readings), min(readings))  # 序列最值： 2 -3
print('参数最值：', max(-3, 2), min(-3, 2),)  # 参数最值： 2 -3
print('多个值参与比较:', max(-3, 2, -1), min(-3, 2, -1))  # 多个值参与比较: 2 -3

# 拓展：空序列没有最值，直接求会触发 ValueError。default 指定此时返回的备用值。
print('空序列默认值：', max([], default=None), min([], default=None))  # 空序列默认值： None None


# ── 5. 按符号拆分，再计算乘方 ──────────────────────────────
# 格式：math.modf(实数) ->  实数 的整数部分与小数部分，两部分的数值符号与 实数 相同，整数部分以浮点型表示。
print('math.modf 负数：', math.modf(value))  # math.modf 负数： (-0.5, -3.0)
print('math.modf 整数：', math.modf(3))  # math.modf 整数： (0.0, 3.0)

# 格式：pow(底数, 指数) -> 幂。底数非零时，负整数指数表示对应正整数次幂的倒数。
print('pow：', pow(2, 3), pow(2, -3))  # pow： 8 0.125

# 拓展：pow(整数底数, 非负整数指数, 非零整数模数) 直接计算模幂。这里求 8 除以 5 的余数。
print('pow 模幂：', pow(2, 3, 5))  # pow 模幂： 3


# ── 6. 舍入到指定位数与求平方根 ────────────────────────────
# 格式：round(数值) -> 最近的整数。恰在 .5 中点时选偶数，
# 所以相邻的 2.5 和 3.5 会一个向下(2)、一个向上(4)。
print('round 整数：', round(2.5), round(3.5))  # round 整数： 2 4

# 格式：round(数值, 位数) -> 舍入后的数值。这里保留两位小数，
# 第三位是 2（小于 5），直接舍去。
print('round 小数：', round(113.0625, 2))  # round 小数： 113.06

# 拓展：2.675 的二进制浮点近似值实际约为 2.6749999999999998，
# 略小于十进制中点 2.675，所以按实际存储值舍入为 2.67（而非 2.68）。
print('round 浮点边界：', round(2.675, 2))  # round 浮点边界： 2.67

# 格式：math.sqrt(非负实数) -> 非负浮点平方根。例如 9 的平方根是 3。
print('math.sqrt：', math.sqrt(9), math.sqrt(0))  # math.sqrt： 3.0 0.0

# 注意：负数没有实数平方根，math.sqrt 会抛 ValueError。
# 需要复数平方根请用 cmath.sqrt。
try:
    math.sqrt(-1)
except ValueError:
    print("负数没有实数平方根")          # 负数没有实数平方根
    print("复数平方根：", cmath.sqrt(-1))  # 复数平方根： 1j
