"""第 12 章 · Agent 工具调用。观察配置隔离、分组去重和状态名冲突。
运行（仓库根目录，已激活 .venv）：python lessons/12-sets/03_agent_sets_demo.py
"""

# 说明：标准库 collections 用于按模型创建独立的分组，copy 用于隔离嵌套配置。
from collections import defaultdict
from copy import deepcopy


# ── 1. 拓展：复制哪些层 ──────────────────────────────
# 注意：这里用集合保存工具名，只关心可用性，不依赖工具顺序。
config = {
    "options": {"tools": {"search", "code"}, "memory": {"enabled": True}}
}
shallow = config.copy()
print("浅拷贝共享选项：", shallow["options"] is config["options"])  # True

# 原理：只改工具时，复制从外层到工具集合的整条路径，其他分支继续共享。
local = config.copy()
local["options"] = config["options"].copy()
local["options"]["tools"] = config["options"]["tools"].copy()
local["options"]["tools"].add("draw")
print("局部工具：", sorted(local["options"]["tools"]))  # ['code', 'draw', 'search']
print("局部复制共享记忆：", local["options"]["memory"] is config["options"]["memory"])  # True


# 格式：deepcopy(对象) -> 深拷贝结果。对这里的普通容器，效果类似 JS 的 structuredClone。
# 格式：def 定义接收配置的函数，return 把修改后的副本交还给调用者。
def customize(settings):
    """为独立会话启用浏览器工具，关闭记忆。"""
    copied = deepcopy(settings)
    copied["options"]["tools"].add("browser")
    copied["options"]["memory"]["enabled"] = False
    return copied


session = customize(config)
print("会话工具：", sorted(session["options"]["tools"]))  # ['browser', 'code', 'search']
print("原工具：", sorted(config["options"]["tools"]))  # ['code', 'search']
print("记忆开关：", session["options"]["memory"], config["options"]["memory"])  # {'enabled': False} {'enabled': True}


# ── 2. 拓展：按模型收集不重复的工具 ──────────────────
# 格式：每条记录依次是模型、工具、状态、消耗的 token 数。for 按位置解包四个值。
records = [
    ("GPT", "search", "success", 100),
    ("GPT", "search", "timeout", 0),
    ("Claude", "code", "cancelled", 0),
    ("GPT", "code", "tokens", 100),
]

# 原理：普通字典显式判断缺键，每次新建独立集合。JS 的 Map 也常用 has 判断。
manual: dict[str, set[str]] = {}
for model, tool, status, tokens in records:
    if model not in manual:
        manual[model] = set()
    manual[model].add(tool)

# 格式：defaultdict(工厂) -> 字典子类实例。传 set 本身，缺键时才调用 set()。
# 注意：get 和 JS 的 Map.get 一样不会插入缺失键；这里用 [] 读取却可能写入。
groups: defaultdict[str, set[str]] = defaultdict(set)
print("只读查询：", groups.get("GPT"), len(groups))  # None 0
print("下标查询：", groups["GPT"], len(groups))  # set() 1

for model, tool, status, tokens in records:
    groups[model].add(tool)
print("两种分组相同：", manual == groups)  # True
print("GPT 用过：", sorted(groups["GPT"]))  # ['code', 'search']
print("Claude 用过：", sorted(groups["Claude"]))  # ['code']


# ── 3. 拓展：动态状态与固定总量分开 ──────────────────
# 注意：如果用同一个字典存状态和总量，状态恰好叫 tokens 时会多计一次。
flat = {"success": 0, "failed": 0, "tokens": 0}
collision = "tokens"
flat[collision] += 1
flat["tokens"] += 100
print("混用字段后的错误总量：", flat["tokens"])  # 101


# 格式：无参函数每次返回新的状态计数字典，作为 defaultdict 的工厂。
def create_counts():
    return {"success": 0, "failed": 0}


def summarize_usage(events):
    """统计所有调用，包括重复工具和未知状态，按模型返回状态次数与总量。"""
    counts: defaultdict[str, dict[str, int]] = defaultdict(create_counts)
    totals: defaultdict[str, int] = defaultdict(int)
    for model, tool, status, tokens in events:
        # 原理：首次访问模型才创建计数表，未见过的状态从 0 开始计数。
        statuses = counts[model]
        statuses[status] = statuses.get(status, 0) + 1
        # 注意：int() 提供初值 0。只给工具名去重，每条记录的消耗都要累加。
        totals[model] += tokens

    # 格式：字典推导式按模型组装普通字典，将动态状态放到独立的 statuses 字段。
    return {
        model: {"statuses": statuses, "tokens": totals[model]}
        for model, statuses in counts.items()
    }


summary = summarize_usage(records)
print("GPT 状态：", summary["GPT"]["statuses"])  # {'success': 1, 'failed': 0, 'timeout': 1, 'tokens': 1}
print("GPT 总量：", summary["GPT"]["tokens"])  # 200
