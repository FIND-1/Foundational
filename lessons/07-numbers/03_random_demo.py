"""第 7 章 · 随机数函数。
用途：区分离散和连续抽样，重放抽样过程并观察洗牌后的原列表。
运行：./.venv/Scripts/python.exe lessons/07-numbers/03_random_demo.py
"""

import random


# ── 1. 从序列或整数范围抽一个值 ────────────────────────────
# 格式：random.choice(非空序列) -> 一个原元素。取一张牌后，它仍留在列表中。
cards = ["A", "B", "C"]
card = random.choice(cards)
print(card)  # A、B 或 C
# 格式：random.randrange(起点, 终点, 步长) -> 整数。从起点按步长列候选值，排除终点。
draw = random.randrange(2, 8, 2)
print(draw)  # 2、4 或 6


# ── 2. 从单位区间抽样 ──────────────────────────────────────
# 格式：random.random() -> float。可能抽到 0.0，结果总小于 1.0。
sample = random.random()
print(0.0 <= sample < 1.0)  # True


# ── 3. 用种子重放抽样 ──────────────────────────────────────
# 格式：random.seed(种子) 重设生成器的起始状态。默认由 Python 选种子，模拟要复现时再手动设置。
# 注意：在同一环境重设同一种子，按相同顺序调用函数，两次产生的整组结果相同。
random.seed(7)
first_pair = (random.random(), random.random())
random.seed(7)
replayed_pair = (random.random(), random.random())
print(first_pair == replayed_pair)  # True
# 场景：可复现的伪随机数适合模拟和游戏。安全令牌需要不可预测的随机源，应使用 secrets 模块。


# ── 4. 在原列表上洗牌 ──────────────────────────────────────
# 格式：random.shuffle(可变序列) -> None。读取原列表观察排列，单次洗牌也可能保持原顺序。
result = random.shuffle(cards)
print(result, cards)  # None，后接 A、B、C 的一种排列


# ── 5. 在两个端点之间取浮点数 ──────────────────────────────
# 格式：random.uniform(端点一, 端点二) -> float。端点可逆序，浮点舍入会影响第二个端点能否取到。
delay = random.uniform(1.5, 2.5)
print(1.5 <= delay <= 2.5)  # True
