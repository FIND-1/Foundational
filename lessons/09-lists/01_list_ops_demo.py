"""第 9 章 · 列表操作与比较。

用途：观察位置删除、原地拼接、嵌套引用与按值比较。
运行（仓库根目录，已激活 .venv）：python lessons/09-lists/01_list_ops_demo.py
"""

# 说明： operator  把常见运算符包装成函数。
import operator


# ── 1. 带负下标的切片 ────────────────────────────────────────────────
# 注意：创建、下标、切片及赋值见 ../02-basic-data-types/03_list_tuple_demo.py 第 1～2 节。
# 格式：列表[头下标:尾下标] -> list，这里 -2 对应 Taobao，切片截止于该项之前。
# 注意：JS 的 sites.slice(1, -2) 也排除尾部两项，读单个倒数下标则写 sites.at(-1)。
sites = ['Google', 'Runoob', 'Zhihu', 'Taobao', 'Wiki']
print("站点切片：", sites[1:-2])  # ['Runoob', 'Zhihu']


# ── 2. 删除指定位置或一段元素 ────────────────────────────────────────
# 格式：del 列表[下标]，删除这项，后面的项向前移；单下标越界会报 IndexError。
# 注意：JS 用 sites.splice(2, 1) 删除一项，delete sites[2] 会留下空槽。
records = ['Google', 'Runoob', 1997, 2000]
del records[2]
print("删除第三项后：", records)  # ['Google', 'Runoob', 2000]

# 格式：del 列表[头下标:尾下标]，删除切片选中的项。
del records[1:]
print("删除第二项到末尾：", records)  # ['Google']


# ── 3. 遍历与原地拼接 ────────────────────────────────────────────────
# 格式：for 变量 in 列表，每轮按顺序取一项；end=" " 让每次输出以空格结尾。
# 注意：JS 对应 for (const item of items)，print 的 end 见 ../01-basic-syntax/functions.md。
print("依次读取：", end="")
for item in [1, 2, 3]:
    print(item, end=" ")  # 1 2 3 （每项后有一个空格）
print()  # 换行

# 格式：列表 += 可迭代对象，在同一个列表末尾逐项追加；+ 创建新外层列表。
# 注意：JS 的 squares.push(...more) 也会影响别名，concat(more) 创建新数组。
squares = [1, 4, 9, 16, 25]
same_squares = squares
squares += [36, 49, 64, 81, 100]
print("从另一个变量读取拼接后的列表：", same_squares)  # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]


# ── 4. 嵌套列表的引用 ────────────────────────────────────────────────
# 注意：逐层索引见 ../02-basic-data-types/03_list_tuple_demo.py 第 1 节。
letters = ['a', 'b', 'c']
numbers = [1, 2, 3]
nested = [letters, numbers]
print("内层列表：", nested[0])  # ['a', 'b', 'c']
print("内层列表第二项：", nested[0][1])  # b

# 注意：嵌套项可共用同一个对象。JS 的 Array(2).fill([0]) 也会让两项共享内层数组。
rows = [[0]] * 2
rows[0][0] = 9
print("重复内层列表后修改第一行：", rows)  # [[9], [9]]


# ── 5. 列表按值比较 ──────────────────────────────────────────────────
# 格式：左列表 == 右列表 -> bool，比较长度和对应位置的值；is 比较对象身份。
# 注意：JS 的两份独立数组用 === 比较引用，即使元素相同也会得到 false。
left = [1, 2]
right = [2, 3]
same_values = [2, 3]
print("分别比较内容：", left == right, same_values == right)  # False True
print("内容相同的列表是否同一对象：", same_values is right)  # False

# 格式：operator.eq(左值, 右值) -> 左值 == 右值的结果。
print("函数形式比较内容：", operator.eq(left, right), operator.eq(same_values, right))  # False True

# 原理：按顺序比较对应元素，第一个不同位置上的 1 小于 2，此时无需比较 9 和 0。
print("列表的大小比较：", [1, 9] < [2, 0])  # True
