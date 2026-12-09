"""第 7 章 · 随机抽样与三角函数。
用途：观察随机区间、洗牌结果与角度单位。
运行：./.venv/Scripts/python.exe lessons/07-numbers/02_random_trig_demo.py
"""

import math
import random


# ── 1. 从离散区间抽样 ──
# 场景：游戏抽牌可以直接从已有序列选一项，每次抽取后牌仍留在原序列中。
# 格式：random.choice(非空序列) -> 随机选中的元素。
cards = ["A", "B", "C"]
card = random.choice(cards)
print(card)  # A、B 或 C

# 格式：random.randrange(起点, 终点, 步长) -> 整数。可抽到起点，终点不参与。
draw = random.randrange(2, 8, 2)
print(draw)  # 2、4 或 6


# ── 2. 就地洗牌 ──
# 格式：random.shuffle(列表) -> None。重新排列原列表，一次洗牌也可能得到原顺序。
result = random.shuffle(cards)
print(result, cards)  # None，后接三个字母的一种排列


# ── 3. 单位和距离 ──
# 格式：math.radians(角度) -> 弧度；math.sin(弧度) -> 正弦值。
# 注意：手上的 90 是角度，先换算为四分之一圈对应的弧度，再交给正弦函数。
angle = math.radians(90)
print(math.sin(angle))  # 1.0

# 格式：math.hypot(横坐标, 纵坐标) -> 到原点的距离，即两坐标平方和的平方根。
print(math.hypot(3, 4))  # 5.0


# ── 4. 数学常量 ──
# 格式：math.pi 为圆周率，math.e 为自然对数的底。直接读取常量值。
print(math.pi, math.e)  # 3.141592653589793 2.718281828459045
