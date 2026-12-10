"""第 7 章 · 随机数函数。
用途：区分离散和连续抽样，重放抽样过程并观察洗牌后的原列表。
运行：./.venv/Scripts/python.exe lessons/07-numbers/03_random_demo.py
"""

import random


# ── 1. 从序列或整数范围抽一个值 ────────────────────────────
# 格式：random.choice(非空序列) -> 一个原元素。取一张牌后，它仍留在列表中。
cards = ["A", "B", "C"]
card = random.choice(cards)
print('抽取卡片：', card)  # 抽取卡片： A、B 或 C

# 格式：random.randrange(起点, 终点, 步长) -> 整数。从起点按步长列候选值，排除终点。
draw = random.randrange(2, 8, 2)
print('随机整数：', draw)  # 随机整数： 2、4 或 6


# ── 2. 从单位区间抽样 ──────────────────────────────────────
# 格式：random.random() -> float。永远返回一个 [0.0, 1.0) 区间内的随机浮点数。
sample = random.random()
print('单位区间：', 0.0 <= sample < 1.0)  # 单位区间： True


# ── 3. 用种子重放抽样 ──────────────────────────────────────
# 格式：random.seed(种子) 重设生成器的起始状态。默认由 Python 选种子，模拟要复现时再手动设置。
# 注意：在同一环境重设同一种子，按相同顺序调用函数，两次产生的整组结果相同。
random.seed(9)                                  # ① 把生成器重置到"种子=9"的起点
first_pair = (random.random(), random.random()) # ② 连续取两个随机数，记为 A、B

random.seed(9)                                  # ③ 再次重置到"种子=9"的同一个起点
replayed_pair = (random.random(), random.random()) # ④ 再连续取两个，记为 A'、B'

print(first_pair == replayed_pair)              # ⑤ A==A' 且 B==B' → True
print('重放随机结果：', first_pair == replayed_pair)  # 重放随机结果： True
# 场景：可复现的伪随机数适合模拟和游戏。安全令牌需要不可预测的随机源，应使用 secrets 模块。


# ── 4. 在原列表上洗牌 ──────────────────────────────────────
# 格式：random.shuffle(可变序列) -> None。
# 原地打乱传入的列表，不返回新列表，返回值恒为 None。
# 洗牌结果要看 cards 本身；单次洗牌也可能恰好保持原顺序（3 个元素有 1/6 概率）。
result = random.shuffle(cards)
print('洗牌结果与列表：', result, cards)  # 洗牌结果与列表： None ['C', 'A', 'B']（后面是打乱后的一种排列）


# ── 5. 抽取一个浮点数范围的值 ───────────────────────────────
# 格式：random.uniform(端点一, 端点二) -> float。
# 返回两端的浮点数；端点可逆序，结果仍落在 [较小, 较大]。
# 内部用 a + (b-a)*random()，random() 不含 1.0，故第二个端点通常取不到，
# 但浮点舍入可能使其偶尔被取到——不要依赖端点是否可达。
delay = random.uniform(1.5, 2.5)
print('随机浮点范围：', 1.5 <= delay <= 2.5)  # 恒为 True：契约就是落在该区间
