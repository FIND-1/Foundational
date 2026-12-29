"""第 11 章 · 比较复制、默认值、视图和合并的效果。

仓库根目录运行：.venv/Scripts/python.exe lessons/11-dictionaries/02_dict_methods_demo.py
"""

# ── 1. 浅拷贝与批量初始化 ────────────────────────────────────
# 格式：变量: dict[键类型, 值类型] = 初值。类型注解供静态检查使用，不会转换数据。
# 注意：类型中的 | 表示多选一，类似 TS 的 Record<string, string[] | string>。
config: dict[str, list[str] | str] = {"tags": ["ui"]}

# 格式：字典.copy() -> dict，复制外层，嵌套对象仍共享，类似 JS 的 {...config}。
draft = config.copy()
tags = draft["tags"]
# 注意：值也可能是字符串，先确认是列表再追加，类似 TS 的 Array.isArray(tags)。
if isinstance(tags, list):
    tags.append("api")
draft["mode"] = "dev"
print("原配置：", config)  # {'tags': ['ui', 'api']}

# 格式：dict.fromkeys(可迭代对象, 初始值) -> dict，省略初始值时各键都指向 None。
# 注意：同一个列表会被所有键共享，类似 JS 的 Array(2).fill([])。
teams = ("web", "app")
shared = dict.fromkeys(teams, [])
shared["web"].append("bug")
print("共享列表：", shared)  # {'web': ['bug'], 'app': ['bug']}

# 格式：每轮执行一次 []，就为当前键创建一个独立列表。
manual: dict[str, list[str]] = {}
for team in teams:
    manual[team] = []
manual["web"].append("bug")
print("逐组初始化：", manual)  # {'web': ['bug'], 'app': []}

# 格式：{键: 初始值 for 键 in 可迭代对象} 每轮重新计算初始值，见第 2 章 Demo 04。
# 注意：类似 JS 的 Object.fromEntries(teams.map(team => [team, []]))，每个团队都有自己的列表。
queues: dict[str, list[str]] = {team: [] for team in teams}
queues["web"].append("bug")
print("独立列表：", queues)  # {'web': ['bug'], 'app': []}


# ── 2. 缺键与已有空值 ────────────────────────────────────────
# 注意：get 只在缺键时回退。JS 的 ({theme: null}).theme ?? "light" 会得到 "light"。
prefs: dict[str, str | int | None] = {"theme": None}
print("显式空值：", prefs.get("theme", "light"))  # None

# 注意：两个 get 都返回 None 时，用 in 检查键，类似 JS 的 map.has(key)。
print("只读结果：", prefs.get("theme"), prefs.get("lang"))  # None None
print("键是否存在：", "theme" in prefs, "lang" in prefs)  # True False

# 场景：只想展示默认语言时用 get，后面需要保存这个默认值时再用 setdefault。
print("临时语言：", prefs.get("lang", "zh"))  # zh

# 注意：Object.entries(obj) 立即返回数组。这里保留视图，稍后再读取。
view = prefs.items()
snapshot = list(view)

# 格式：字典.setdefault(键, 默认值) -> 已有值或新写入的值，默认值可省略为 None。
# 注意：类似 JS 先用 map.has(key) 判断，仅缺键时 map.set(key, value)，再 map.get(key)。
print("保留空值：", prefs.setdefault("theme", "light"))  # None
language = prefs.setdefault("lang", "zh")
print("新增语言：", language)  # zh


# ── 3. 更新与动态视图 ────────────────────────────────────────
# 格式：字典.update(映射) -> None，同名覆盖，新键追加。JS 的 Object.assign 返回目标对象。
result = prefs.update({"theme": "dark", "size": 14})
print("更新返回值：", result)  # None
print("早先的快照：", snapshot)  # [('theme', None)]
print("现在的视图：", list(view))  # [('theme', 'dark'), ('lang', 'zh'), ('size', 14)]


# ── 4. 删除并取回结果 ────────────────────────────────────────
# 格式：字典.pop(键, 默认值) -> 被删的值，缺键返回默认值，省略默认值时缺键报 KeyError。
# 注意：JS 的 map.delete("lang") 只返回是否删成功。
print("取走语言：", prefs.pop("lang"))  # zh
print("再次取语言：", prefs.pop("lang", "en"))  # en

# 格式：字典.popitem() -> tuple，移除最后插入的键值对，空字典报 KeyError。
prefs["theme"] = "auto"
print("最后插入的项：", prefs.popitem())  # ('size', 14)
print("剩余配置：", prefs)  # {'theme': 'auto'}


# ── 5. 拓展：合并配置 ────────────────────────────────────────
# 格式：左字典 | 右字典 -> dict，创建新字典，冲突取右值，类似 JS 的 {...base, ...patch}。
base = {"size": 12}
patch = {"size": 16, "lang": "zh"}
merged = base | patch
print("合并前后：", base, merged)  # {'size': 12} {'size': 16, 'lang': 'zh'}

# 格式：左字典 |= 右侧数据，原地更新，和 update 一样也接受键值对序列。
base |= [("size", 18)]
print("原地更新：", base)  # {'size': 18}
