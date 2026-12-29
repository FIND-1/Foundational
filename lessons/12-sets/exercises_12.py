"""第 12 章练习（分「基础练习」与「进阶练习」两层）。"""

# ── 基础练习（必做）────────────────────────────────
# 1. 按首次访问顺序去重，得到列表，保留 routes。
routes = ["/docs", "/", "/docs", "/api", "/"]
history = ...

# 2. 用集合推导式收集非空标签，去掉两端空白并转小写，忽略纯空白项。
labels = [" UI ", "ui", " ", "Api", "", " API "]
normalized = ...

# 3. 从 required 中找出尚未授予的权限，得到集合，保留两个输入。
required = {"read", "edit", "share"}
granted = ["read", "export", "read"]
missing = ...

# 4. 原地加入整枚标签和配置中的键，分别记录两次调用的返回值。
tags = {"html"}
original = tags
tag = "css"
config = {"js": True, "ts": False}
add_result = ...
update_result = ...

# 5. 在 pending 上依次移除 expired 和 stale，允许缺失，分别记录调用返回值。
pending = {"home", "docs", "old"}
expired = "old"
expired_result = ...
stale = "legacy"
discard_result = ...

# 6. 判断选中项是否为可选项的真子集，以及是否与禁用项无交集。
selected = {"a", "b"}
options = {"b", "a"}
disabled = {"c"}
strict_subset = ...
allowed = ...


# ── 进阶练习（选做）────────────────────────────────
# 前置：def、return、元组、集合运算和推导式。两题都不要修改输入。
# 格式：list[str] 表示字符串列表，-> 后是返回类型，此处为两个字符串集合组成的元组。
def diff_routes(before: list[str], after: list[str]) -> tuple[set[str], set[str]]:
    """传入两个路径列表，返回 (新增路径集合, 删除路径集合)。忽略重复，允许空列表。"""
    raise NotImplementedError("练习待完成")


def can_publish(granted: set[str], required: set[str], blocked: set[str]) -> bool:
    """传入三个权限集合。具备全部必需权限且未持有任何禁用权限时返回 True，否则 False。

    必需权限可为空，禁用规则仍然生效。必需与禁用冲突时拒绝发布。
    """
    raise NotImplementedError("练习待完成")
