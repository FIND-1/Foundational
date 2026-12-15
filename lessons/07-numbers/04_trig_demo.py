"""第 7 章 · 三角函数与数学常量。
用途：把方向和距离换成水平、竖直分量，再从坐标找回方向和距离。
运行：./.venv/Scripts/python.exe lessons/07-numbers/04_trig_demo.py
"""

import math


# ── 1. 角度、弧度和圆周率 ──────────────────────────────────
# 原理：圆周率 π 是周长与直径的比值。弧度数等于弧长除以半径，一圈是 360°，也是 2π 弧度。
# 格式：math.radians(角度) -> float，返回对应的弧度数。90° 是四分之一圈。
# 注意：JS 常写 90 * Math.PI / 180 转成弧度，反向换算用弧度乘以 180 / Math.PI。
quarter_turn = math.radians(90)
print('角度转弧度：', quarter_turn)  # 角度转弧度： 1.5707963267948966

# 格式：math.degrees(弧度) -> float，返回对应的角度数。
print('弧度转角度：', math.degrees(quarter_turn))  # 弧度转角度： 90.0


# ── 2. 单位圆上的点 ────────────────────────────────────────
# 原理：以原点为圆心、半径为 1 的圆叫单位圆。点 (x, y) 先写横坐标，再写纵坐标。
# 注意：从正 x 轴出发，逆时针转 90° 就从最右点转到了最高点。示意图见 README.md「三角函数」。
right_point = (1, 0)
top_point = (0, 1)
print('单位圆最右点和最高点：', right_point, top_point)  # 单位圆最右点和最高点： (1, 0) (0, 1)


# ── 3. 正三角函数与位移分量 ────────────────────────────────
# 格式：math.cos(弧度) -> float，返回该角的余弦值。
# 原理：在单位圆上，余弦值等于对应点的横坐标。
print('math.cos：', math.cos(0))  # math.cos： 1.0

# 格式：math.sin(弧度) -> float，返回该角的正弦值。
# 原理：在单位圆上，正弦值等于对应点的纵坐标。
# 注意：JS 的 Math.sin、Math.cos 也接收弧度。求 90° 的正弦要写 Math.sin(Math.PI / 2)。
print('math.sin：', math.sin(quarter_turn))  # math.sin： 1.0

# 格式：math.tan(弧度) -> float，返回该角的正切值。
# 原理：余弦非零时，正切等于正弦除以余弦，也就是从原点到该点的斜率 y / x。
print('math.tan：', math.tan(0))  # math.tan： 0.0

# 场景：沿 30° 方向移动 10 个单位。先换成弧度，再把单位圆的两个分量都乘以移动距离。
# 注意：只在打印时舍入，保留两位小数的写法见 02_math_demo.py 第 6 节。
angle = math.radians(30)
distance = 10
dx = distance * math.cos(angle)
# 注意：JS 在默认 Canvas 坐标系中向下为正。要画出这里向上的位移，屏幕纵坐标应减去 dy。
dy = distance * math.sin(angle)
print('水平和竖直位移：', round(dx, 2), round(dy, 2))  # 水平和竖直位移： 8.66 5.0


# ── 4. 反三角函数与方向角 ──────────────────────────────────
# 原理：多个角可有相同的三角函数值。反三角函数从约定范围内选出一个角，称为主值。
# 格式：math.acos(余弦值)、math.asin(正弦值) -> float，分别返回反余弦、反正弦的弧度值。
# 注意：输入均在 [-1, 1] 内，越界会像 math.sqrt(-1) 一样抛出 ValueError。
# 注意：JS 的 Math.acos(2) 返回 NaN，Python 的 math.acos(2) 抛 ValueError。
print('acos(0) 与 asin(1)：', math.acos(0), math.asin(1))  # acos(0) 与 asin(1)： 1.5707963267948966 1.5707963267948966

# 注意：acos 的主值范围是 [0, π]，asin 是 [-π/2, π/2]。同样输入 -1，选出的角不同。
print('acos(-1) 与 asin(-1)：', math.acos(-1), math.asin(-1))  # acos(-1) 与 asin(-1)： 3.141592653589793 -1.5707963267948966

# 格式：math.atan(正切值) -> float，返回反正切的弧度值。有限输入的主值范围为 (-π/2, π/2)。
# 原理：从原点看，点 (3, 4) 在右上方，点 (-3, -4) 在左下方。两者的斜率 y / x 都是 4 / 3。
x, y = 3, 4
# 注意：下面都先把反三角函数返回的弧度换成度，便于直接比较方向。
first_angle = math.degrees(math.atan(y / x))
third_angle = math.degrees(math.atan((-y) / (-x)))
print('atan 同斜率（度）：', round(first_angle, 2), round(third_angle, 2))  # atan 同斜率（度）： 53.13 53.13

# 格式：math.atan2(纵坐标 y, 横坐标 x) -> float，返回从正 x 轴转向点 (x, y) 的方向角（弧度）。
# 原理：分开传入 y 和 x 可以保留两个符号。先求方向角，再换成度数，负角表示顺时针旋转。
# 注意：JS 的 Math.atan2(y, x) 也先传 y 再传 x，结果同样是弧度。
first_direction = math.degrees(math.atan2(y, x))
third_direction = math.degrees(math.atan2(-y, -x))
print('atan2 两个方向（度）：', round(first_direction, 2), round(third_direction, 2))  # atan2 两个方向（度）： 53.13 -126.87

# 注意：水平方向斜率为零。点 (0, 1) 在正 y 轴上，y / x 会除以零，atan2 可直接接收这两个坐标。
print('水平和竖直方向（弧度）：', math.atan(0), math.atan2(1, 0))  # 水平和竖直方向（弧度）： 0.0 1.5707963267948966


# ── 5. 用坐标计算距离 ──────────────────────────────────────
# 格式：math.hypot(横坐标, 纵坐标) -> float，返回这组坐标的欧氏范数，即点到原点的直线距离。
# 原理：两条直角边的长度分别为 3 和 4，斜边长度是两者平方和的非负平方根。
# 注意：JS 的 Math.hypot(3, 4) 也得到 5，可用于计算鼠标拖动的直线距离。
print('math.hypot：', math.hypot(x, y))  # math.hypot： 5.0

# 场景：求任意两点之间的距离。先算横、纵两个方向的坐标差，再把差值当作一组坐标传进去。
start_x, start_y = 1, 1
end_x, end_y = 4, 5
print('两点距离：', math.hypot(end_x - start_x, end_y - start_y))  # 两点距离： 5.0

# 注意：直接传四个原始坐标会把它们当成四个分量，算出的不是两点距离。
print('四个分量：', round(math.hypot(start_x, start_y, end_x, end_y), 4))  # 四个分量： 6.5574


# ── 6. 数学常量回顾 ────────────────────────────────────────
# 格式：math.pi 是圆周率 π，math.e 是自然对数的底，两者都是浮点近似值。
print('math.pi 与 math.e：', math.pi, math.e)  # math.pi 与 math.e： 3.141592653589793 2.718281828459045
