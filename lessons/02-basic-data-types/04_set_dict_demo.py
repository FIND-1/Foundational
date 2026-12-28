"""第 2 章 · 集合（Set）与字典（Dictionary）。

用途：演示集合的创建、成员测试和四种集合运算，字典的创建、读写、视图、dict() 构造与字典推导式。
运行（仓库根目录，已激活 .venv）：python lessons/02-basic-data-types/04_set_dict_demo.py
"""

# ── 1. 集合：创建与成员测试 ───────────────────────────────────────────
# 格式：{元素, 元素, ...} -> set（自动去重）；元素 in 集合 -> bool（检查是否存在）
# 注意：集合无序，每次打印的顺序可能不同（in 见第 1 章 01_syntax_demo.py 末尾）
sites = {'Google', 'Taobao', 'Runoob', 'Facebook', 'Zhihu', 'Baidu'}
print(sites)  # 元素无序，每次输出顺序可能不同

if 'Runoob' in sites:
    print('Runoob 在集合中')    # Runoob 在集合中
else:
    print('Runoob 不在集合中')  # 不会执行


# ── 2. 集合运算 ───────────────────────────────────────────────────────
# 格式：set(字符串或序列) -> set（把每个字符放进集合并去重；详见第 1 章 functions.md）
a = set('abracadabra')
b = set('alacazam')
print(a)           # {'a', 'b', 'c', 'd', 'r'}（顺序不固定）

# 格式：a - b 差集（在 a 不在 b）；a | b 并集；a & b 交集；a ^ b 对称差集（只在其中一个）
print(a - b)  # {'b', 'd', 'r'}（顺序不固定）
print(a | b)  # {'a', 'b', 'c', 'd', 'l', 'm', 'r', 'z'}（顺序不固定）
print(a & b)  # {'a', 'c'}（顺序不固定）
print(a ^ b)  # {'b', 'd', 'l', 'm', 'r', 'z'}（顺序不固定）

# 格式：sorted(集合) -> 排好序的新列表（原集合不变）
# 场景：打印或比较集合结果时，先排序可让输出顺序固定
print("排序后的差集、并集：", sorted(a - b), sorted(a | b))      # ['b', 'd', 'r'] ['a', 'b', 'c', 'd', 'l', 'm', 'r', 'z']
print("排序后的交集、对称差集：", sorted(a & b), sorted(a ^ b))  # ['a', 'c'] ['b', 'd', 'l', 'm', 'r', 'z']

# 注意：len(集合) 是去重后的数量，{1, 2, 3, 3} 只有 3 个元素（保留重复需用 list 或 tuple）
first = {1, 2, 3, 3}
print("去重后的数量：", len(first))  # 3

# 格式：set() -> 空集合；{} -> 空字典
# 注意：不能用 {} 建空集合；两者在 bool() 中都为 False
print("set() 和 {} 的类型：", type(set()), type({}))    # <class 'set'> <class 'dict'>
print("空集合、空字典的真假：", bool(set()), bool({}))  # False False


# ── 3. 字典：创建与读写 ───────────────────────────────────────────────
# 格式：{} 空字典；{键: 值, 键: 值} 直接创建；字典[键] = 值 写入/覆盖；字典[键] 读取
# 注意：字符串键必须加引号；键可以是整数/元组等不可变类型且保持原类型（更接近 JS 的 Map）；不能用点号 d.key
# 注意：Python 3.7 起字典保持插入顺序
my_dict = {}
my_dict['one'] = "1 - 菜鸟教程"
my_dict[2] = "2 - 菜鸟工具"

tinydict = {'name': 'runoob', 'code': 1, 'site': 'www.runoob.com'}

print(my_dict['one'])       # 1 - 菜鸟教程
print(my_dict[2])           # 2 - 菜鸟工具
print(tinydict)             # {'name': 'runoob', 'code': 1, 'site': 'www.runoob.com'}

# 格式：字典.keys() -> 所有键的视图；字典.values() -> 所有值的视图
print(tinydict.keys())      # dict_keys(['name', 'code', 'site'])
print(tinydict.values())    # dict_values(['runoob', 1, 'www.runoob.com'])


# ── 4. dict() 构造与字典推导式 ────────────────────────────────────────
# 格式：dict([(键1, 值1), (键2, 值2)]) -> dict（把每对元组的第一项作键、第二项作值）
print(dict([('Runoob', 1), ('Google', 2), ('Taobao', 3)]))  # {'Runoob': 1, 'Google': 2, 'Taobao': 3}

# 拓展：for 变量 in 序列: 依次取出每项执行缩进块（类似 JS 的 for (const x of [2, 4, 6])）
# 注意：下面每轮以 x 作键、x ** 2 作值写入 squares（如 x=2 时 squares[2] = 4），最终得到 {2: 4, 4: 16, 6: 36}
squares = {}
for x in (2, 4, 6):
    squares[x] = x ** 2
print("循环写入：", squares)  # {2: 4, 4: 16, 6: 36}

# 拓展：推导式用一行替代上面的 for 循环，等价于 JS 的 .filter().map()
# 阅读顺序：先读 for，再读 if，最后看左边产出
# 格式：{键: 值 for 变量 in 序列} -> dict；外层改 [] 是列表推导式、改 {}（无冒号）是集合推导式；() 是生成器，不是元组
# 场景：只用于构建新容器；逻辑复杂或需分步调试时，展开成上面的 for 循环更清晰
print("字典推导式：", {x: x ** 2 for x in (2, 4, 6)})                      # {2: 4, 4: 16, 6: 36}
# 拓展：过滤条件 if 写在 for 后面（不可写 else）；三元“真值 if 条件 else 假值”写在 for 前面（对应 JS 条件 ? 真值 : 假值）
print("列表推导式（过滤）：", [x * 10 for x in (1, 2, 3, 4) if x > 2])     # [30, 40]
print("集合推导式（去重）：", {x % 3 for x in (1, 2, 4, 5)})               # {1, 2}
print("带三元变换：", ["偶" if x % 2 == 0 else "奇" for x in (1, 2, 3)])  # ['奇', '偶', '奇']

# 格式：dict(键名=值, ...) -> dict（关键字参数名自动变成字符串键，如 "Runoob"）
print(dict(Runoob=1, Google=2, Taobao=3))  # {'Runoob': 1, 'Google': 2, 'Taobao': 3}


# ── 5. 字典的常用读取方式 ─────────────────────────────────────────────
person = {"name": "Rain", "age": 18}
person["age"] = 19
person["city"] = "上海"
print("按键读取：", person["name"])  # Rain

# 格式：字典.get(键, 默认值) -> 对应的值或默认值（不传默认值时返回 None）
# 场景：不确定键在不在时用 get()，不会报错也不会新增键（类似 JS 的 obj.job ?? "未填写"）
print("读取不存在的键：", person.get("job", "未填写"))  # 未填写
print("get 后仍没有 job：", "job" in person)            # False（in 检查字典的键）

# 格式：字典.items() -> (键, 值) 元组视图；list(视图) -> 普通列表
print("所有键：", list(person.keys()))    # ['name', 'age', 'city']
print("所有值：", list(person.values()))  # ['Rain', 19, '上海']
print("键值对：", list(person.items()))   # [('name', 'Rain'), ('age', 19), ('city', '上海')]


# ── 6. 拓展：观察字典的两种报错 ───────────────────────────────────────
# 注意：用 [] 读不存在的键直接抛 KeyError（JS 对象返回 undefined）；try / except 见第 1 章 01_syntax_demo.py 第 7 节
try:
    _ = person["job"]
except KeyError as error:
    print("拓展 - 缺少的键：", error)  # 'job'

# 注意：字典的键必须可哈希（不可变）；列表可变，作键会抛 TypeError
# 拓展：exec 仅运行这里的固定反例，见第 1 章 02_strings_demo.py 第 5 节。
try:
    exec('_ = {[1, 2]: "列表作键"}')
except TypeError as error:
    print("拓展 - 列表作键：", error)  # unhashable type: 'list'
