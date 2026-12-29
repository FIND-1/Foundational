"""第 12 章 · 集合运算。比较去重顺序、运算输入与推导式。
运行（仓库根目录，已激活 .venv）：python lessons/12-sets/01_set_ops_demo.py
"""

# ── 1. 去重时要保留什么顺序 ─────────────────────────
numbers = [3, 1, 2, 3, 2, 4]
print("按数值升序：", sorted(set(numbers)))  # [1, 2, 3, 4]

# 格式：dict.fromkeys(序列) 按首次出现顺序建键，再用 list 取出键。
# 注意：JS 的 [...new Set(numbers)] 保留插入顺序，Python 的 list(set(numbers)) 无此保证。
unique = list(dict.fromkeys(numbers))
print("按首次出现：", unique)  # [3, 1, 2, 4]


# ── 2. 两个集合，或一个集合加一个列表 ─────────────────
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print("仅左侧：", sorted(a - b))  # [1, 2]
print("仅右侧：", sorted(b - a))  # [5, 6]

# 格式：集合.union(可迭代对象) -> set，合并去重；intersection 只取共有元素。
# 注意：JS 的 | 和 & 是按位运算。Python 的 a | [3, 4] 会抛 TypeError。
incoming = [3, 4, 5, 6]
print("并集：", sorted(a.union(incoming)))  # [1, 2, 3, 4, 5, 6]
print("交集：", sorted(a.intersection(incoming)))  # [3, 4]

# 格式：集合.difference(可迭代对象) -> set，从左侧删掉右侧也有的项，只剩左侧独有。
# 注意：差集有方向，5、6 只在右侧，不会进结果；要两侧独有项用下面的 symmetric_difference。
# 格式：集合.symmetric_difference(可迭代对象) -> set，取两侧各自独有的项。
print("差集：", sorted(a.difference(incoming)))  # [1, 2]
print("对称差集：", sorted(a.symmetric_difference(incoming)))  # [1, 2, 5, 6]
print("左侧未变：", sorted(a))  # [1, 2, 3, 4]


# ── 3. 生成或筛选后去重 ─────────────────────────────
# 格式：{表达式 for 变量 in 可迭代对象 if 条件} -> set，可省略 if 条件。
# 注意：range(1, 6) 取 1 到 5，不含右端点。JS 可用 new Set(arr.map(x => x * x))。
squares = {x * x for x in range(1, 6)}
print("平方：", sorted(squares))  # [1, 4, 9, 16, 25]

# 原理：逐个取字符，通过条件后才放入集合；重复的 r 只保留一次。
letters = {x for x in "abracadabra" if x not in "abc"}
print("排除 abc：", sorted(letters))  # ['d', 'r']

# 场景：从简单文件名提取不区分大小写的扩展名，忽略无点或以点结尾的名称。
# 注意：假设输入不含路径或隐藏文件。和 JS 的 name.split(".").at(-1) 一样取最后一段。
files = ["app.TS", "main.ts", "ui.theme.CSS", "README", "draft."]
extensions = {
    name.split(".")[-1].lower()
    for name in files
    if "." in name and not name.endswith(".")
}
print("扩展名：", sorted(extensions))  # ['css', 'ts']
