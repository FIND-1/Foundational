"""第 9 章 · 列表函数与方法。

用途：演示列表的极值、查找、增删、排序、浅拷贝与推导式。
运行（仓库根目录，已激活 .venv）：python lessons/09-lists/02_list_methods_demo.py
"""

# ── 1. 取最大与最小元素 ──────────────────────────────────────────────
# 格式：max(可迭代对象)、min(可迭代对象) -> 原来的最大项或最小项。
# 注意：JS 可用 Math.max(...scores) 和 Math.min(...scores)，Python 空列表默认报 ValueError。
scores = [4, 2, 9]
print("最大和最小的分数：", max(scores), min(scores))  # 9 2

# 拓展：空列表可以通过仅限关键字的 default 指定结果，这里用 None 表示没有分数。
print("空列表没有分数：", max([], default=None))  # None


# ── 2. 追加、计数与扩展 ──────────────────────────────────────────────
# 注意：append 和 JS push 的返回值差异见 ../02-basic-data-types/03_list_tuple_demo.py 第 2 节。
# 格式：append(元素) 把整个列表放进一个新位置，返回 None。
items: list[int | list[int]] = [1]
more = [2, 3]
items.append(more)
print("整项追加：", items)  # [1, [2, 3]]

# 格式：列表.count(值) -> int，相等的元素有几项就返回几。
# 注意：JS 可写 tags.filter(tag => tag === "ui").length。
tags = ["ui", "api", "ui"]
print("ui 的出现次数：", tags.count("ui"))  # 2

# 格式：列表.extend(可迭代对象) -> None，把对象里的每一项追加到原列表。
# 注意：JS 的 items.push(...more) 也逐项追加，但返回新长度。
items = [1]
extended = items.extend(more)
print("逐项追加和返回值：", items, extended)  # [1, 2, 3] None


# ── 3. 查下标、插入和删除 ────────────────────────────────────────────
# 格式：列表.index(值) -> int，返回第一项匹配的下标。
# 注意：JS 的 tags.indexOf("missing") 返回 -1，Python 找不到时抛 ValueError。
print("第一个 ui 的下标：", tags.index("ui"))  # 0

# 拓展：index 的第二个位置参数是起点，第三个参数若给出是排除的终点。
print("从下标 1 开始查找 ui：", tags.index("ui", 1))  # 2

# 格式：列表.insert(下标, 元素) -> None，在该位置前放入一项。
# 注意：JS 可写 tags.splice(1, 0, "docs")，其返回值是空数组。
tags.insert(1, "docs")
print("插入 docs 后：", tags)  # ['ui', 'docs', 'api', 'ui']

# 格式：列表.pop(下标) -> 被删的元素；省略下标时删最后一项。
# 注意：JS 的 pop() 只删最后一项，指定下标可以用 splice(i, 1)[0]。
removed_tag = tags.pop(1)
print("按位置取出 docs：", removed_tag, tags)  # docs ['ui', 'api', 'ui']

# 格式：列表.remove(值) -> None，删除第一项匹配；找不到时报 ValueError。
# 注意：JS 可先 indexOf，再在下标非负时 splice(i, 1)。
tags.remove("ui")
print("按值删除第一个 ui：", tags)  # ['api', 'ui']


# ── 4. 倒序、排序与清空 ──────────────────────────────────────────────
# 格式：列表.reverse() -> None，直接倒转当前顺序，不比较大小。
# 注意：JS 的 reverse() 也原地倒转，但返回原数组。
scores = [10, 1, 2]
scores.reverse()
print("原地倒序：", scores)  # [2, 1, 10]

# 场景：需要保留当前顺序时，sorted 直接返回新列表，类似 JS 的 scores.toSorted((a, b) => a - b)。
ordered = sorted(scores)
print("排序副本和原列表：", ordered, scores)  # [1, 2, 10] [2, 1, 10]

# 格式：列表.sort() -> None，原地升序；reverse=True 改为降序。
# 注意：JS 的数字数组用 scores.sort((a, b) => a - b) 才按数值升序，并返回原数组。
sort_result = scores.sort()
print("原地排序和返回值：", scores, sort_result)  # [1, 2, 10] None

# 拓展：key=len 用每项的长度作为排序依据；等长的 ui 和 qa 相对顺序不变。
# 注意：JS 可用 names.sort((a, b) => b.length - a.length)，本例的字符串全是 ASCII。
names = ["ui", "docs", "qa"]
names.sort(key=len, reverse=True)
print("按长度从大到小排序：", names)  # ['docs', 'ui', 'qa']

# 格式：列表.clear() -> None，清空原列表，所有引用都能看到变化。
# 注意：JS 可设置 scores.length = 0，重新赋 [] 会让变量指向另一个对象。
scores_alias = scores
scores.clear()
print("通过别名读取清空结果：", scores_alias)  # []


# ── 5. 浅拷贝 ────────────────────────────────────────────────────────
# 格式：列表.copy() -> list，新列表保留原来的元素引用。
# 注意：与 JS 的 rows.slice() 或 [...rows] 一样，外层可独立增删，内层列表共享。
rows = [[1], [2]]
copied_rows = rows.copy()
copied_rows.append([3])
copied_rows[0][0] = 9
print("浅拷贝后的原列表：", rows)  # [[9], [2]]
print("浅拷贝后的新列表：", copied_rows)  # [[9], [2], [3]]


# ── 6. 拓展：列表推导式 ──────────────────────────────────────────────
# 格式：先遍历每项，再判断是否保留，最后把计算结果追加到新列表。
values = [1, 2, 3, 4]
squares = []
for value in values:
    if value > 2:
        squares.append(value * value)
print("循环筛选后平方：", squares)  # [9, 16]

# 格式：[新值 for 变量 in 可迭代对象 if 条件] -> list，if 条件可以省略。
# 注意：JS 可写 values.filter(value => value > 2).map(value => value * value)。
comprehension = [value * value for value in values if value > 2]
print("推导式筛选后平方：", comprehension)  # [9, 16]

# 注意：Demo 01 的 [[0]] * 2 重复引用同一行。这里每轮都创建新列表。
# 注意：JS 同样可用 Array.from({length: 2}, () => [0]) 逐行创建。
# 格式：用 _ 表示不需要本轮的编号，只需要重复创建两次。
grid = [[0] for _ in range(2)]
grid[0][0] = 9
print("独立创建每行：", grid)  # [[9], [0]]
