"""第 7 章 · 随机数函数。
用途：区分离散和连续抽样，重放抽样过程并观察洗牌后的原列表。
运行：./.venv/Scripts/python.exe lessons/07-numbers/03_random_demo.py
"""

# 说明：random 用于随机抽取和洗牌。
import random


# ── 1. 从序列或整数范围抽一个值 ────────────────────────────
# 格式：random.choice(非空序列) -> 随机选中的一个元素。取一张牌后，它仍留在列表中。
# 注意：JS 常写 cards[Math.floor(Math.random() * cards.length)]，先随机选下标，再取元素。
cards = ["A", "B", "C"]
card = random.choice(cards)
print('抽取卡片：', card)  # 抽取卡片： A、B 或 C

# 格式：random.randrange(起点, 终点, 步长) -> int，从按步长排列的候选整数中随机选一个，排除终点。
draw = random.randrange(2, 8, 2)
print('随机整数：', draw)  # 随机整数： 2、4 或 6


# ── 2. 从单位区间抽样 ──────────────────────────────────────
# 格式：random.random() -> float。永远返回一个 [0.0, 1.0) 区间内的随机浮点数。
# 注意：JS 的 Math.random() 也包含 0、排除 1。
sample = random.random()
print('单位区间：', 0.0 <= sample < 1.0)  # 单位区间： True


# ── 3. 用种子重放抽样 ──────────────────────────────────────
# 格式：random.seed(种子) -> None，重设生成器的起始状态。默认由 Python 选种子，模拟要复现时再手动设置。
# 注意：在同一环境重设同一种子，按相同顺序调用函数，两次产生的整组结果相同。
# 注意：JS 的 Math.random 没有标准的设种接口，传入 9 也不能重置序列。
random.seed(9)                                  # ① 把生成器重置到"种子=9"的起点
first_pair = (random.random(), random.random()) # ② 连续取两个随机数，记为 A、B

random.seed(9)                                  # ③ 再次重置到"种子=9"的同一个起点
replayed_pair = (random.random(), random.random()) # ④ 再连续取两个，记为 A'、B'

# 注意：比较两组结果时，同时检查两次抽样的值和顺序。
print('重放随机结果：', first_pair == replayed_pair)  # 重放随机结果： True
# 场景：可复现的伪随机数适合模拟和游戏。安全令牌需要不可预测的随机源，应使用 secrets 模块。


# ── 4. 在原列表上洗牌 ──────────────────────────────────────
# 格式：random.shuffle(可变序列) -> None，原地打乱各元素的顺序。
# 注意：从 cards 读取洗牌结果。三张不同的牌共有六种排列，原顺序也有 1/6 的概率出现。
# 注意：JS 的数组没有内置 shuffle。用 sort(() => Math.random() - 0.5) 无法保证各排列等概率。
result = random.shuffle(cards)
print('洗牌结果与列表：', result, cards)  # 洗牌结果与列表： None ['B', 'C', 'A']（沿用上面的种子和调用顺序）


# ── 5. 抽取一个浮点数范围的值 ───────────────────────────────
# 格式：random.uniform(端点一, 端点二) -> float，在两个端点之间均匀抽取一个浮点数，端点可逆序。
# 原理：用 a + (b - a) * random.random() 将单位区间映射到目标区间。
# 注意：random.random() 取不到 1.0，但浮点舍入可能让最终结果等于第二个端点。
delay = random.uniform(1.5, 2.5)
print('随机浮点范围：', 1.5 <= delay <= 2.5)  # 随机浮点范围： True
