"""第 11 章字典练习（分「基础练习」与「进阶练习」两层）。"""

# ── 基础练习 ─────────────────────────────────────────────────────────

# 1. 读取可选配置，缺键时使用  None 要保留。两次读取都不能写入。
settings = {"theme": None}
fallback = "auto"
theme = settings.get("theme", fallback)
font = settings.get("font", fallback)

# 2. 让 "lang" 缺失时才写入 default_lang，保存这次调用的返回值。
profile = {"name": "Rain"}
default_lang = "zh"
language = profile.setdefault("lang", default_lang)

# 3. 保存键的动态视图和更新前的键列表，再用 patch 原地更新 options。
# update_result 保存更新方法的返回值。
options: dict[str, int | str] = {"size": 12}
patch = {"size": 16, "mode": "dark"}
original = options
live_keys = options.keys()
old_keys = list(options.keys())
update_result = options.update(patch)

# 4. 先取走 "token" 的值，再取走最后插入的键值对。观察已有键更新后的顺序。
cache = {"first": 1, "token": "abc", "last": 3}
# 注意：更新已有键不会改变插入顺序，"first" 仍排在最前。
cache["first"] = 4
token = cache.pop("token")
last_pair = cache.popitem()

# 5. 为每个分组建立独立的空列表。可将省略号所在行替换成多行代码。
groups = ("ui", "api")
# 注意：每轮都新建一个 []，与 dict.fromkeys(groups, []) 的共享列表不同。
buckets: dict[str, list[str]] = {}
for group in groups:
    buckets[group] = []

# 6. 接口显式返回了空值，另一个字段被省略。根据字段名判断键是否存在。
# 结果都应为布尔值，保留响应内容。
response = {"avatar": None, "label": "nickname"}
avatar_key = "avatar"
nickname_key = "nickname"
# 格式：键 in 字典 -> bool，值为 None 的键依然算存在。
has_avatar = avatar_key in response
has_nickname = nickname_key in response


# ── 进阶练习（选做）───────────────────────────────────────────────────
# 格式：-> 标注返回类型。dict[键类型, 值类型] 可以嵌套，object 表示任意对象。


def merge_settings(defaults, overrides) -> dict[str, object]:
    """1. 用用户配置覆盖默认配置，返回新的字典，两个输入字典保持不变。

    两个字典的键都是字符串，只合并顶层。已有键的位置不变，新键按 overrides 中的顺序追加。
    显式传入的 None、False、0 和空字符串都有效。嵌套值整体替换，保留引用。
    前置知识：第 1 章 def、return，本章浅拷贝、更新和插入顺序。
    """
    # 格式：dict(映射) -> 新的浅拷贝，外层独立，嵌套值仍是同一对象。
    merged = dict(defaults)
    # 格式：字典.update(映射) -> None，同名键原位覆盖，新键按 overrides 顺序追加。
    merged.update(overrides)
    return merged


def group_requests(records) -> dict[tuple[str, str], list[int]]:
    """2. 按 (请求方法, 路径) 分组，返回每组对应的状态码列表。

    records 是 (方法字符串, 路径字符串, 整数状态码) 组成的列表。
    组按首次出现排序，组内保留原顺序和重复值，各组列表独立。
    空输入返回空字典，不修改输入。
    前置知识：第 9 章列表追加，第 10 章遍历解包与复合键，本章缺键初始化。
    """
    grouped: dict[tuple[str, str], list[int]] = {}
    for method, path, status in records:
        key = (method, path)
        # 格式：字典.setdefault(键, 默认值) -> 已有值或新写入的值，缺键时写入这里的 []。
        # 注意：每次循环新建 []，各组列表互不共享；键按首次出现的顺序插入。
        grouped.setdefault(key, []).append(status)
    return grouped


def count_events(events) -> dict[str, dict[str, int]]:
    """3. 返回按页面统计事件次数的嵌套字典。

    events 是 (页面名, 事件名) 字符串对组成的列表。外层键是页面名，
    每个页面的值是独立的字典，键为事件名，值为该事件在该页出现的整数次数。
    只收录实际出现的页面和事件。空输入返回空字典，不修改输入。
    前置知识：第 2 章字典读写，第 10 章遍历解包，本章 get 与 setdefault。
    """
    counts: dict[str, dict[str, int]] = {}
    for page, event in events:
        # 注意：默认值 {} 每轮新建，各页面的内层字典互不共享。
        page_counts = counts.setdefault(page, {})
        # 格式：字典.get(键, 缺省值) -> 原值或缺省值，这里缺键按 0 次起算。
        page_counts[event] = page_counts.get(event, 0) + 1
    return counts
