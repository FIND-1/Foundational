"""第 7 章 · 三角函数与数学常量。
用途：区分角度与弧度，读取方向角、计算长度，再使用圆周率和自然常数。
运行：./.venv/Scripts/python.exe lessons/07-numbers/04_trig_demo.py
"""

import math


# ── 1. 同一个角的两种单位 ──────────────────────────────────
# 格式：一圈是 360 度；用弧长除以半径度量同一个角，一圈就是 2π 弧度。
# 格式：math.radians(角度) -> 弧度。四分之一圈是 90 度，也是 π/2 弧度。
quarter_turn = math.radians(90)
print('角度转弧度：', quarter_turn)  # 角度转弧度： 1.5707963267948966


# ── 2. 从三角函数值或坐标找角 ──────────────────────────────
# 格式：math.acos(余弦值)、math.asin(正弦值) -> 角的弧度。90 度的余弦为 0，正弦为 1。
# 注意：两者的输入范围都是 [-1, 1]，越界会像 math.sqrt(-1) 一样抛出 ValueError。
print('acos(0) 与 asin(1)：', math.acos(0), math.asin(1))  # acos(0) 与 asin(1)： 1.5707963267948966 1.5707963267948966

# 注意：多个角可以有相同的三角函数值。反三角函数在约定范围内选出的那个角叫主值。
# 注意：acos 的主值范围为 [0, π]，asin 为 [-π/2, π/2]。同样输入 -1，分别得到半圈和负四分之一圈。
print('acos(-1) 与 asin(-1)：', math.acos(-1), math.asin(-1))  # acos(-1) 与 asin(-1)： 3.141592653589793 -1.5707963267948966

# 格式：math.atan(有限斜率) -> 主值角，范围为 (-π/2, π/2)。math.atan2(纵坐标, 横坐标) -> 从正横轴转向该点的角。
# 注意：点 (0, 1) 在正纵轴上，atan2 可以直接处理横坐标为零的情形。
print('math.atan 与 math.atan2：', math.atan(0), math.atan2(1, 0))  # math.atan 与 math.atan2： 0.0 1.5707963267948966


# ── 3. 从角求分量，从坐标求长度 ────────────────────────────
# 格式：math.cos(弧度) -> 单位圆上该方向的横坐标。沿正横轴时角为 0。
print('math.cos：', math.cos(0))  # math.cos： 1.0

# 格式：math.hypot(横坐标, 纵坐标) -> 点到原点的直线距离，即两坐标平方和的平方根。
print('math.hypot：', math.hypot(3, 4))  # math.hypot： 5.0

# 格式：math.sin(弧度) -> 单位圆上该方向的纵坐标。向上转四分之一圈，纵坐标为 1。
print('math.sin：', math.sin(quarter_turn))  # math.sin： 1.0

# 格式：math.tan(弧度) -> 正弦除以余弦。沿正横轴时斜率为零。
print('math.tan：', math.tan(0))  # math.tan： 0.0

# 格式：math.degrees(弧度) -> 角度。把开头的弧度换回度数。
print('弧度转角度：', math.degrees(quarter_turn))  # 弧度转角度： 90.0


# ── 4. 直接读取数学常量 ────────────────────────────────────
# 格式：math.pi 是圆周率 π，math.e 是自然对数的底，两者都是浮点近似值。
print('math.pi 与 math.e：', math.pi, math.e)  # math.pi 与 math.e： 3.141592653589793 2.718281828459045
