"""第 10 章 · 元组的创建、运算与遍历。

用途：比较逗号分组、名称绑定以及列表和元组的连接赋值。
运行（仓库根目录，已激活 .venv）：python lessons/10-tuples/01_tuple_ops_demo.py
"""

# ── 1. 逗号、圆括号与构造器 ──────────────────────────────────────────
# 注意：Python 的逗号在这里打包成元组。JS 的 (10, 20) 是逗号表达式，结果为 20。
point = 10, 20
print("省略圆括号：", point)  # (10, 20)
print("空元组、单项、分组：", (), (50,), (50))  # () (50,) 50

# 注意：range(5) 提供 0 到 4，见第 8 章 README 的进度条示例。
print("从整数区间创建元组：", tuple(range(5)))  # (0, 1, 2, 3, 4)


# ── 2. 经由列表生成更新后的元组 ────────────────────────────────────────
# 注意：JS 的 Object.freeze([...items]) 也只限制外层。可先编辑外层副本再冻结。
sites = ("Google", "Runoob", "Taobao")
# 格式：变量名: list[str] 表示列表可放任意字符串，类似 TS 的 string[]。
items: list[str] = list(sites)
items[0] = "Baidu"
items.append("Python")
updated = tuple(items)
print("原站点：", sites)  # ('Google', 'Runoob', 'Taobao')
print("更新后的站点：", updated)  # ('Baidu', 'Runoob', 'Taobao', 'Python')


# ── 3. 删除名称绑定 ────────────────────────────────────────────────────
# 格式：del 变量名。模块顶层删除后再读取该名称会抛 NameError，其他引用仍可使用。
# 注意：JS 的 delete obj.key 删除的是对象属性，const/let 绑定没有对应的删除写法。
alias = sites
del sites
print("删除名称后从别名读取：", alias)  # ('Google', 'Runoob', 'Taobao')


# ── 4. 连接赋值与别名 ──────────────────────────────────────────────────
# 注意：元组 += 类似 JS 的 coords = [...coords, 30]，普通列表 += 类似 push。
coords = point
coords += (30,)
print("元组连接后：", coords, point)  # (10, 20, 30) (10, 20)
values = [10, 20]
previous = values
values += [30]
print("列表连接后：", values, previous)  # [10, 20, 30] [10, 20, 30]

# 注意：Python 元组按对应值比较，JS 的 [1, 2] === [1, 2] 比引用，结果为 false。
# 原理：首项相同，再比较第二项 2 和 3。已知各项时直接写元组，无需先建列表。
left, right = (1, 2), (1, 3)
print("元组等值和大小比较：", left == (1, 2), left < right)  # True True


# ── 5. 带编号遍历 ──────────────────────────────────────────────────────
# 格式：enumerate(可迭代对象) -> enumerate，每轮给出 (从 0 开始的编号, 元素)。
# 格式：for 编号, 元素 in ... 依次把每对值交给两个变量，解包规则见 Demo 02。
# 注意：类似 JS 的 for (const [i, site] of sites.entries())，JS 每轮给数组。
for index, site in enumerate(alias):
    print("编号和站点：", index, site)  # 0 Google / 1 Runoob / 2 Taobao

# 格式：enumerate(可迭代对象, start=1) 从 1 开始编号，仍从第一项读取。
# 注意：JS 的 entries() 从 0 开始，展示时通常写 i + 1。
for number, site in enumerate(alias, start=1):
    print("展示序号：", number, site)  # 1 Google / 2 Runoob / 3 Taobao
