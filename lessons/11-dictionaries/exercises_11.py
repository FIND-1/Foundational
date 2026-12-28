"""第 11 章字典练习（基础练习）。"""

# 1. 读取可选配置，缺键时使用  None 要保留。两次读取都不能写入。
settings = {"theme": None}
fallback = "auto"
theme =  settings.get("theme", fallback)
font = settings.get("font", None)  # 读取 "font"

# 2. 让 "lang" 缺失时才写入 default_lang，保存这次调用的返回值。
profile = {"name": "Rain"}
default_lang = "zh"
language =  profile.setdefault("lang", default_lang)  # 写入 "lang"

# 3. 保存键的动态视图和更新前的键列表，再用 patch 原地更新 options。
# update_result 保存更新方法的返回值。
options: dict[str, int | str] = {"size": 12}
patch = {"size": 16, "mode": "dark"}
original = options
live_keys = ...
old_keys = ...
update_result = ...

# 4. 先取走 "token" 的值，再取走最后插入的键值对。观察已有键更新后的顺序。
cache = {"first": 1, "token": "abc", "last": 3}
cache["first"] = 4
token = ...
last_pair = ...

# 5. 为每个分组建立独立的空列表。可将省略号所在行替换成多行代码。
groups = ("ui", "api")
buckets = ...

# 6. 接口显式返回了空值，另一个字段被省略。根据字段名判断键是否存在。
# 结果都应为布尔值，保留响应内容。
response = {"avatar": None, "label": "nickname"}
avatar_key = "avatar"
nickname_key = "nickname"
has_avatar = ...
has_nickname = ...
