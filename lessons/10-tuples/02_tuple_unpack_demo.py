"""第 10 章 · 元组的打包、解包与展开。

用途：观察位置对应、星号收集目标及函数中的星号用法。
运行（仓库根目录，已激活 .venv）：python lessons/10-tuples/02_tuple_unpack_demo.py
"""

# ── 1. 普通解包 ────────────────────────────────────────────────────────
# 格式：变量甲, 变量乙, ... = 可迭代对象。按顺序给变量赋值。
# 注意：Python 数量不符就抛 ValueError。JS 的 const [a, b] = [1] 让 b 为 undefined。
person = ("Runoob", 18, "Python")
name, age, language = person
print("解包记录：", name, age, language)  # Runoob 18 Python


# ── 2. 扩展解包与交换 ──────────────────────────────────────────────────
# 格式：变量甲, *其余, 变量乙 = 可迭代对象。其余用 list 收集未分到固定位置的所有项。
# 注意：同一级只能有一个星号目标。JS 解构 const [a, ...rest] = values 的 rest 只能放末尾。
numbers = (1, 2, 3, 4, 5)
first, *middle, last = numbers
print("收集中间：", first, middle, last)  # 1 [2, 3, 4] 5

# 格式：变量甲, 变量乙 = 变量乙, 变量甲。先读取右边，再赋值给左边。
# 注意：JS 可写 [a, b] = [b, a]，两边都用数组形式。
first, last = last, first
print("交换两端：", first, last)  # 5 1

first, *rest = numbers
print("收集末尾：", first, rest)  # 1 [2, 3, 4, 5]
*rest, last = numbers
print("收集开头：", rest, last)  # [1, 2, 3, 4] 5

# 注意：固定目标已有足够元素时，星号可以收集到空列表。
first, *middle, last = (1, 2)
print("没有剩余元素：", first, middle, last)  # 1 [] 2


# ── 3. 忽略字段与嵌套解包 ──────────────────────────────────────────────
# 注意：_ 是普通变量名，约定后续不使用。JS 的 const [name, , lang] 可留空一位。
name, _, language = person
print("跳过年龄：", name, language)  # Runoob Python
first, *_, last = numbers
print("只读两端：", first, last)  # 1 5

# 格式：变量甲, (变量乙, 变量丙) = 嵌套结构。每一级都按各自的结构解包。
# 注意：JS 对应 const [name, [age, language]] = person。
nested = ("Runoob", (18, "Python"))
name, (age, language) = nested
print("解包两级：", name, age, language)  # Runoob 18 Python


# ── 4. 拓展：在元组字面量中展开 ───────────────────────────────────────
# 格式：(*可迭代对象, *其他可迭代对象) -> tuple，按顺序逐项收集。
# 注意：JS 对应用 [...left, ...right] 创建数组，Python 这里得到元组。
left = (1, 2)
right = (3, 4)
print("展开两个元组：", (*left, *right))  # (1, 2, 3, 4)
print("展开时插入元素：", (0, *left, 9))  # (0, 1, 2, 9)
print("混合展开：", (*left, *[3, 4], *range(5, 8)))  # (1, 2, 3, 4, 5, 6, 7)


# ── 5. 拓展：收集和展开位置实参 ───────────────────────────────────────
# 格式：def 函数名(*参数名): 收集额外的位置实参，函数体内参数为 tuple。
# 注意：JS 的 function total(...args) 收集为数组。Python 的 args 是惯用名。
def total(*args):
    # 格式：sum(可迭代对象) -> 累加结果，从 0 起相加，可对照 JS reduce 的初值 0。
    return sum(args)


print("求和及空输入：", total(1, 2, 3), total())  # 6 0

# 格式：函数名(*可迭代对象)，依次展开为各个位置实参，类似 JS 的 fn(...values)。
print("展开元组传入求和：", total(*numbers))  # 15


# 注意：固定参数的函数要求展开后的实参个数符合签名，少传或多传都可能抛 TypeError。
def introduce(name, age, language):
    print("介绍：", name, age, language)  # Runoob 18 Python


introduce(*person)


# ── 6. 遍历嵌套元组 ────────────────────────────────────────────────────
# 注意：JS 同样能在 for (const [name, score] of students) 中解构每条记录。
students = (("Tom", 90), ("Jack", 85), ("Lucy", 95))
print("第二条姓名：", students[1][0])  # Jack
for name, score in students:
    print(f"成绩：{name}: {score}")  # 成绩：Tom: 90 / 成绩：Jack: 85 / 成绩：Lucy: 95
