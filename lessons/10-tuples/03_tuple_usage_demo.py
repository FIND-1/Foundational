"""第 10 章 · 元组的查询与实际使用。

用途：观察元组查找、内层引用、复合字典键和函数成组返回。
运行（仓库根目录，已激活 .venv）：python lessons/10-tuples/03_tuple_usage_demo.py
"""

# ── 1. 内置函数接收元组 ────────────────────────────────────────────────
numbers = (2, 10, 8)
strings = ("2", "10", "8")
print("数字最大最小：", max(numbers), min(numbers))  # 10 2
print("字符串最大最小：", max(strings), min(strings))  # 8 10
ordered = sorted(numbers)
print("排序所得列表：", ordered)  # [2, 8, 10]
print("把排序结果转回元组：", tuple(ordered))  # (2, 8, 10)

# 格式：any(可迭代对象)、all(可迭代对象) -> bool，分别测试至少一项为真和每项为真。
# 注意：JS 的 some(Boolean)、every(Boolean) 用 JS 真值规则，[[]].some(Boolean) 为 true。
print("至少一项为真：", any((0, 1, 0)), any(([],)))  # True False
print("每项都为真和空输入：", all((1, 2, 3)), any(()), all(()))  # True False True


# ── 2. 统计与查找 ──────────────────────────────────────────────────────
# 格式：元组.count(值) -> int，返回匹配次数。JS 可用 items.filter(x => x === "ui").length。
tags = ("ui", "api", "ui")
print("匹配次数和缺失次数：", tags.count("ui"), tags.count("docs"))  # 2 0

# 格式：元组.index(值, 起点, 终点) -> int，返回首个匹配在原元组的下标。
# 注意：起点和终点可省略，终点排除。JS indexOf 找不到返回 -1，Python 抛 ValueError。
print("全部与指定范围的下标：", tags.index("ui"), tags.index("ui", 1, 3))  # 0 2
try:
    tags.index("ui", 1, 2)
except ValueError as error:
    print("指定范围内找不到：", error)  # tuple.index(x): x not in tuple


# ── 3. 外层引用固定，内层对象可变 ──────────────────────────────────────
# 注意：JS 的 Object.freeze([1, 2, [3, 4]]) 也可以继续修改内层数组。
record = (1, 2, [3, 4])
items = record[2]
items.append(5)
print("内层列表与原引用：", record, record[2] is items)  # (1, 2, [3, 4, 5]) True


# ── 4. 用坐标元组作字典键 ──────────────────────────────────────────────
# 注意：JS 的 Map 用 [10, 20] 作键按引用查找。Python 可用等值的坐标元组查同一键。
point = (10, 20)
locations = {(0, 0): "Origin", point: "Point A"}
x, y = point
print("等值坐标查找：", locations[(x, y)])  # Point A

# 注意：元组内的列表不可哈希，因此整个元组也不能作字典键。
try:
    invalid = {(1, [2, 3]): "Point B"}
except TypeError as error:
    print("复合键含有列表：", error)  # unhashable type: 'list'


# ── 5. 拓展：函数返回成组数据 ──────────────────────────────────────────
# 格式：return 表达式甲, 表达式乙, ... -> tuple。多个值在返回前打包。
# 注意：JS 可 return [a + b, a - b, a * b]，然后用 const [sum, diff, product] 解构。
def calculate(a, b):
    return a + b, a - b, a * b


total, difference, product = calculate(10, 5)
print("和、差、积：", total, difference, product)  # 15 5 50
