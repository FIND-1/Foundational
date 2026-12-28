"""第 10 章基础练习。"""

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
