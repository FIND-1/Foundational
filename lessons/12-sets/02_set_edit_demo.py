"""第 12 章 · 集合修改与比较。观察别名、删除边界和包含关系。
运行（仓库根目录，已激活 .venv）：python lessons/12-sets/02_set_edit_demo.py
"""

# ── 1. 加一个元素，或逐个加入 ─────────────────────────
sites = {"Google", "Runoob", "Taobao"}
# 格式：集合.add(元素) -> None，重复添加无影响。JS 的 Set.add 返回集合自身，可链式调用。
sites.add("Facebook")
sites.add("Google")
print("站点：", sorted(sites))  # ['Facebook', 'Google', 'Runoob', 'Taobao']

# 格式：集合.update(可迭代对象, ...) -> None，依次加入各输入的元素。
ids = {1, 2, 3}
ids.update([4, 5])
ids.update((6, 7), {8, 9})
print("批量添加：", sorted(ids))  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# 注意：JS 的 new Set(["ui"]) 和 add("ui") 一样保留整个字符串，update("ui") 会拆开。
tags = {"web"}
tags.add("ui")
tags.update("ui")
print("字符串：", sorted(tags))  # ['i', 'u', 'ui', 'web']

# 格式：set[int | str] 标注集合元素可以是整数或字符串，类似 TS 的 Set<number | string>。
# 注意：直接遍历字典取键。key=str 只按字符串排，不转换输出元素。
mixed: set[int | str] = {1, 2}
scores = {"a": 10, "b": 20}
print("直接构造：", sorted(set(scores)))  # ['a', 'b']
mixed.update(scores)
print("加入键：", sorted(mixed, key=str))  # [1, 2, 'a', 'b']
mixed.update(scores.values())
print("再加入值：", sorted(mixed, key=str))  # [1, 10, 2, 20, 'a', 'b']


# ── 2. 删除时是否允许缺失 ─────────────────────────────
# 格式：集合.remove(元素) -> None，缺失时抛 KeyError；discard 允许缺失。
# 注意：JS 的 sites.delete("Facebook") 在缺失时返回 false，discard 不返回布尔值。
sites.remove("Facebook")
sites.discard("Facebook")
sites.discard("Taobao")
print("保留站点：", sorted(sites))  # ['Google', 'Runoob']

# 格式：集合.pop() -> 被移除的任意元素；空集抛 KeyError。不能像 JS 数组那样取末项。
pool = {"Google", "Runoob", "Taobao", "Facebook"}
removed = pool.pop()
print("已移除：", removed not in pool, len(pool))  # True 3


# ── 3. 计数、清空与成员判断 ──────────────────────────
sites.add("Taobao")
print("添加前：", len(sites))  # 3
sites.add("Google")
print("重复添加后：", len(sites))  # 3

# 格式：集合.clear() -> None，清空原对象，别名也能看到变化。
alias = pool
pool.clear()
print("清空后：", alias, len(alias))  # set() 0

# 注意：JS 用 sites.has("Runoob")，in 检查的是属性。
print("成员：", "Runoob" in sites, "Facebook" in sites, "Facebook" not in sites)  # True False True


# ── 4. 包含关系 ─────────────────────────────────────
a = {1, 2}
b = {1, 2, 3, 4}
c = {5, 6}
# 格式：a.issubset(b)、b.issuperset(a) -> bool，判断 a 是否全部包含在 b 中。
# 格式：a.isdisjoint(c) -> bool，没有公共元素时为真。
print("子集、超集、不相交：", a.issubset(b), b.issuperset(a), a.isdisjoint(c))  # True True True

# 格式：<= 和 >= 允许相等，< 和 > 要求严格包含。JS 用 isSubsetOf、isSupersetOf。
print("包含：", a <= b, a < b, b >= a, b > a)  # True True True True
print("相等：", a <= a, a < a)  # True False


# 场景：检查 Agent 工具是否齐全，是否命中禁用项。只判断重叠时无需构造交集。
# 注意：JS 可用 required.isSubsetOf(available) 和 available.isDisjointFrom(blocked)。
required = {"search"}
available = {"search", "code"}
blocked = {"browser"}
print("工具齐全：", required <= available)  # True
print("命中禁用项：", not available.isdisjoint(blocked))  # False


# ── 5. 不可变集合与相等性 ───────────────────────────
frozen = frozenset([1, 2, 3, 3])
other = frozenset([3, 4, 5])
print("冻结后：", sorted(frozen), type(frozen))  # [1, 2, 3] <class 'frozenset'>
print("并集与交集：", sorted(frozen | other), sorted(frozen & other))  # [1, 2, 3, 4, 5] [3]
nested = {frozenset(a), frozenset({3, 4})}
print("内层集合数：", len(nested))  # 2

# 注意：JS 的 new Set([true, 1]).size 是 2，Python 中 True == 1。
print("等值元素数：", len({True, 1}))  # 1


# ── 6. 拓展：复制后原地更新 ─────────────────────────
# 格式：集合.copy() -> set，浅拷贝。JS 可用 new Set(b)。
# 格式：difference_update 移除输入中的元素，intersection_update 只保留共有元素，均返回 None。
working = b.copy()
working.difference_update([1])
print("去掉 1：", sorted(working))  # [2, 3, 4]
working.intersection_update([2, 3])
print("保留共有项：", sorted(working))  # [2, 3]

# 格式：集合.symmetric_difference_update(可迭代对象) -> None，原地保留两侧独有项。
working.symmetric_difference_update([3, 4])
print("对称差更新：", sorted(working), sorted(b))  # [2, 4] [1, 2, 3, 4]


# ── 7. 拓展：两个集合的原地运算 ───────────────────────
# 格式：|= 合并，-= 移除，&= 保留共有项，^= 切换指定项的成员资格。
# 注意：修改原 set，别名同步变化。JS 的 Set.union 返回新集合。
enabled = {"search", "code"}
visible = enabled
enabled |= {"browser"}
print("新增工具：", sorted(visible))  # ['browser', 'code', 'search']
enabled -= {"code"}
print("移除工具：", sorted(visible))  # ['browser', 'search']
enabled &= {"search", "draw"}
print("限制范围：", sorted(visible))  # ['search']
enabled ^= {"search", "draw"}
print("切换工具：", sorted(visible))  # ['draw']


# ── 8. 拓展：观察两种 KeyError ───────────────────────
# 注意：这里只捕获预期的 KeyError，让后面的示例能继续运行。
queue = {"search"}
try:
    queue.remove("browser")
except KeyError:
    print("指定项缺失：", sorted(queue))  # ['search']

queue.clear()
try:
    queue.pop()
except KeyError:
    print("空集无法取出：", len(queue))  # 0
