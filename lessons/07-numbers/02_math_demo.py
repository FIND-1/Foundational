"""第 7 章 · 数学函数。
用途：区分绝对值、取整与舍入，并观察指数、对数和平方根的含义。
运行：./.venv/Scripts/python.exe lessons/07-numbers/02_math_demo.py
"""

# 说明：cmath 用于计算复数平方根 ,math 用于取整、求实数平方根等数学运算。
import cmath

import math


# ── 1. 绝对值和向上取整 ────────────────────────────────────
# 格式：abs(数) -> 绝对值。整数和浮点数各自保留类型，复数返回浮点数形式的模长。
# 原理：实数的绝对值是数轴上到零的距离。复数 a + bj 的模长为 √(a² + b²)，即实部与虚部平方和的非负平方根。
# 注意：JS 求实数绝对值用 Math.abs(-10)，求这里的复数模长可以写 Math.hypot(3, 4)。
change = -10
print('abs：', abs(change), abs(3 + 4j))  # abs： 10 5.0

# 格式：math.ceil(实数) -> int，向上取整，返回大于等于输入的最小整数。
# 注意：JS 的 Math.ceil(-3.5) 也得到 -3，向上指朝正无穷方向。
value = -3.5
print('math.ceil：', math.ceil(4.1), math.ceil(value))  # math.ceil： 5 -3


# ── 2. 自然指数、浮点绝对值和向下取整 ───────────────────────
# 原理：指数表示幂运算中底数要升到的次数。自然常数 e 约为 2.71828，写作 math.e。
# 格式：math.exp(指数) -> float，返回 e 的指定次幂。
# 注意：JS 对应 Math.exp(1)，常量写作 Math.E。
print('math.exp：', math.exp(1))  # math.exp： 2.718281828459045

# 注意：指数为 1 时，也可以直接用 ** 计算 e 的一次方。
print('math.e 的幂：', math.e ** 1)  # math.e 的幂： 2.718281828459045

# 格式：math.fabs(实数) -> float，返回实数的绝对值。
print('abs 与 math.fabs：', abs(change), math.fabs(change))  # abs 与 math.fabs： 10 10.0

# 格式：math.floor(实数) -> int，向下取整，返回小于等于输入的最大整数。
# 注意：JS 的 Math.floor(-3.5) 得到 -4，Math.trunc(-3.5) 向零截断得到 -3。
print('math.floor：', math.floor(4.9), math.floor(value))  # math.floor： 4 -4


# ── 3. 用对数找回指数 ──────────────────────────────────────
# 格式：math.log(正数, 底数) -> float，返回该数以指定底数为底的对数。省略底数时用 e。
# 原理：对数回答“底数升到几次方能得到这个数”。例如 10 的二次方是 100。
# 注意：JS 的 Math.log 只算自然对数，第二个参数会被忽略。以 10 为底可写 Math.log10(100)。
print('math.log：', math.log(math.e), math.log(100, 10))  # math.log： 1.0 2.0

# 格式：math.log10(正数) -> float，返回以 10 为底的对数。
print('math.log10：', math.log10(100))  # math.log10： 2.0


# ── 4. 找一组数据中的最大值和最小值 ────────────────────────
# 格式：max(序列)、min(序列) -> 原序列中最大、最小的元素。也可以直接给两个或更多数。
# 注意：JS 用 Math.max(...readings) 将数组展开为多个参数，Python 的 max 可以直接接收列表。
readings = [-3, 2, -1]
print('序列最值：', max(readings), min(readings))  # 序列最值： 2 -3

print('参数最值：', max(-3, 2), min(-3, 2))  # 参数最值： 2 -3

print('多个值参与比较：', max(-3, 2, -1), min(-3, 2, -1))  # 多个值参与比较： 2 -3

# 拓展：空序列没有最值，直接求会触发 ValueError。default 指定此时返回的备用值。
print('空序列默认值：', max([], default=None), min([], default=None))  # 空序列默认值： None None


# ── 5. 按符号拆分，再计算乘方 ──────────────────────────────
# 格式：math.modf(实数) -> (小数部分, 整数部分)。两项都是 float，符号与输入相同。
# 注意：对于这里的 -3.5，JS 可用 [value % 1, Math.trunc(value)] 取出同样的两部分。
print('math.modf 负数：', math.modf(value))  # math.modf 负数： (-0.5, -3.0)

print('math.modf 整数：', math.modf(3))  # math.modf 整数： (0.0, 3.0)

# 格式：pow(底数, 指数) -> 幂。底数非零时，负整数指数表示对应正整数次幂的倒数。
base, exponent = 2, 3
print('pow：', pow(base, exponent), pow(base, -exponent))  # pow： 8 0.125

# 格式：math.pow(底数, 指数) -> float。JS 的 Math.pow 同样按浮点数计算。
# 场景：两个整数做非负整数次幂，直接用 ** 保留整数结果，无需转回 int。
print('浮点幂与整数幂：', math.pow(base, exponent), base ** exponent)  # 8.0 8

# 拓展：pow(整数底数, 非负整数指数, 非零整数模数) 直接计算模幂。这里求 8 除以 5 的余数。
# 注意：JS 的 Math.pow 只用前两个参数。这个小整数示例可写 Math.pow(2, 3) % 5。
print('pow 模幂：', pow(base, exponent, 5))  # pow 模幂： 3


# ── 6. 舍入到指定位数与求平方根 ────────────────────────────
# 格式：round(数值) -> 最近的整数。恰在 .5 中点时选偶数，
# 所以相邻的 2.5 和 3.5 会一个向下(2)、一个向上(4)。
# 注意：JS 的 Math.round 遇到中点选较大的整数，Math.round(2.5) 和 Math.round(3.5) 分别得到 3 和 4。
print('round 整数：', round(2.5), round(3.5))  # round 整数： 2 4

# 格式：round(数值, 位数) -> 舍入后的数值。这里保留两位小数，
# 第三位是 2（小于 5），直接舍去。
# 注意：JS 的 (113.0625).toFixed(2) 返回字符串 "113.06"，这里的 round 返回 float。
print('round 小数：', round(113.0625, 2))  # round 小数： 113.06

# 拓展：2.675 的二进制浮点近似值实际约为 2.6749999999999998，
# 略小于十进制中点 2.675，所以按实际存储值舍入为 2.67（而非 2.68）。
print('round 浮点边界：', round(2.675, 2))  # round 浮点边界： 2.67

# 格式：math.sqrt(非负实数) -> float，返回非负平方根。3 和 -3 的平方都是 9，函数取非负的那个。
print('math.sqrt：', math.sqrt(9), math.sqrt(0))  # math.sqrt： 3.0 0.0

# 注意：负数没有实数平方根，math.sqrt 会抛 ValueError。
# 拓展：cmath.sqrt(数值) -> complex，返回复数主平方根。1j 的平方是 -1。
# 注意：JS 的 Math.sqrt(-1) 返回 NaN，Python 的 math.sqrt(-1) 会进入下面的异常处理分支。
try:
    math.sqrt(-1)
except ValueError:
    print("负数没有实数平方根")          # 负数没有实数平方根
    print("复数平方根：", cmath.sqrt(-1))  # 复数平方根： 1j
