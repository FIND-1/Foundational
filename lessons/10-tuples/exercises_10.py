"""第 10 章元组练习（分「基础练习」与「进阶练习」两层）。"""

# ── 基础练习 ─────────────────────────────────────────────────────────

# 1. 用扩展解包把第一个、最后一个站点和中间站点分别交给首项、末项、中间列表。
sites = ("home", "search", "profile", "settings")
first_site, *middle_sites, last_site = sites

# 2. 让 route 引用 original_route，再用连接赋值为 route 追加单项 "checkout"。
#    original_route 需要继续保留原来的两个元素。
original_route = ("home", "cart")
route = original_route + ("checkout",)

# 3. 统计 target 在 tags 中出现的次数。从 search_start 开始查找首个匹配。
tags = ("api", "ui", "docs", "ui", "ci")
target = "ui"
search_start = 2
match_count = tags.count(target)
match_index = tags.index(target, search_start) if target in tags[search_start:] else -1


# ── 进阶练习（选做）───────────────────────────────────────────────────
# 格式：-> 标注返回类型。tuple[...] 按位置列出类型，list[str] 是字符串列表。
# 注意：| None 表示也可以返回 None，类似 TS 的联合类型。


def split_route(parts) -> tuple[str, list[str], str] | None:
    """1. 将路由片段元组拆成 (入口, 中间片段列表, 目标页)。

    parts 是字符串元组。用扩展解包保留顺序和重复项。
    恰好两项时中间列表为空。少于两项时整次调用返回 None。
    前置知识：第 1 章 def、return、if，本章扩展解包和返回元组。
    """
    if len(parts) < 2:
        return None
    start, *middle, end = parts
    return start, middle, end


def match_window(events, target, start, stop) -> tuple[int, int]:
    """2. 返回 (范围内的匹配次数, 首次匹配在原元组中的下标)。

    events 是事件名元组，target 是事件名。整数边界遵循 events[start:stop]
    的切片规则，允许负数和越界。范围为空或未命中时返回 (0, -1)。
    前置知识：第 1 章函数与条件判断，第 2 章切片，本章 count、index 和打包。
    """
    
    window = events[start:stop]
    count = window.count(target)
    if count == 0:
        return 0, -1
    return count, events.index(target, start, stop)
