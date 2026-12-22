"""第 9 章列表练习（分「基础练习」与「进阶练习」两层）。"""

# ── 基础练习 ─────────────────────────────────────────────────────────

# 1. 把 extra 中的每个任务追加到 queue，保留原列表对象。
# 将追加调用的返回值赋给 queue_result。
queue = ["login", "search"]
queue_alias = queue
extra = ("profile", "logout")
queue_result = queue.extend(list(extra))

# 2. 从 labels 中按值删除第一个 "todo"，再按下标移除删除后列表的第二项。
# 将按下标移除的值赋给 removed_label，保留 labels 指向的原列表对象。
labels = ["todo", "review", "todo", "release"]
labels_alias = labels
labels.remove("todo")
removed_label = labels.pop(1)

# 3. 取 samples 的浅拷贝赋给 sample_copy，然后对副本原地按升序排序。
# 保留 samples 的顺序，将排序调用的返回值赋给 sample_sort_result。
samples = [12, 2, 10]
sample_copy = samples.copy()    
sample_sort_result = sample_copy.sort()


# ── 进阶练习 ─────────────────────────────────────────────────────────

def promote_task(tasks, name):
    """返回任务列表副本。将首个匹配 name 的任务移到最前，未命中时保持原顺序。

    tasks 是字符串列表，name 是待提升的任务名。输入列表应保持原样。
    前置知识：第 1 章 def / return、if、第 6 章成员判断、本章列表方法。
    """
    # 1. 取 tasks 的浅拷贝赋给 promoted。
    promoted = tasks.copy()

    # 2. 如果 name 在 promoted 中，先移除首个匹配项，再在最前插入该项。
    if name in promoted:
        promoted.remove(name)
        promoted.insert(0, name)

    # 3. 返回 promoted。
    return promoted
