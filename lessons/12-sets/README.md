# 第 12 章 · 集合

学习模式：Delta Learning（差异学习）

阅读材料：[菜鸟教程 · Python3 集合](../../source/12-sets.html)

## 学习步骤

1. 读到「集合推导式」，运行 [Demo 01](01_set_ops_demo.py)。先预测访问记录去重后，第一项是否仍是原来的第一项。
2. 读完「集合的基本操作」至总结，运行 [Demo 02](02_set_edit_demo.py)。每次调用前先判断原集合是否改变，再看返回值。对照[速查](functions.md)查阅完整方法表。
3. 独立完成[基础练习](exercises_12.py)并验证。选做两道进阶函数题，分别处理路由变更和发布权限。
4. 选读「Agent 实践」，运行 [Demo 03](03_agent_sets_demo.py)，区分工具去重、调用次数与 token 总量。

## 知识点比对

| 分级 | 学习范围 |
| --- | --- |
| 已掌握 | [第 2 章 Demo 04 第 1～2 节](../02-basic-data-types/04_set_dict_demo.py)的创建、去重、成员判断、计数及四种运算 |
| 已接触待巩固 | [第 2 章 Demo 04](../02-basic-data-types/04_set_dict_demo.py)的基础集合推导式、[第 3 章](../03-type-conversion/functions.md)的不可变集合、[第 10 章](../10-tuples/03_tuple_usage_demo.py)的可哈希元组、[第 11 章](../11-dictionaries/functions.md)的字典键顺序与 fromkeys |
| 新增知识 | 带条件过滤的集合推导式、运算方法的输入范围、原地增删、子集与真子集、不相交判断 |
| 拓展知识 | 【补充】按字符串比较混合类型、原地运算符与异常、Agent 配置隔离、按模型分组和动态状态统计 |

## 学习验收标准

- [ ] 阅读完成
- [ ] 理解检查完成，能预测前两个 Demo 的输出，解释为什么不能指定 pop 的结果，以及相等的两个集合用 < 和 <= 比较有什么区别。
- [ ] 基础练习通过，能说明何时保序、何时原地修改，通过 `-m basic` 验证。
- [ ] 进阶练习通过（选做），能解释空输入和权限冲突，通过 `-m advanced` 验证。
- [ ] 本章完成

## 文件

| 文件 | 用途 |
| --- | --- |
| [01_set_ops_demo.py](01_set_ops_demo.py) | 去重顺序、差集方向、方法与推导式 |
| [02_set_edit_demo.py](02_set_edit_demo.py) | 添加、删除、关系、冻结与原地更新 |
| [03_agent_sets_demo.py](03_agent_sets_demo.py) | 选读，配置隔离、工具去重与状态统计 |
| [functions.md](functions.md) | 原文第 4 张表，17 个集合方法及 len，另附两项标准库调用 |
| [exercises_12.py](exercises_12.py) | 6 组基础题（必做）、2 道进阶函数题（选做） |
| [test_demos_12.py](test_demos_12.py) / [test_exercises_12.py](test_exercises_12.py) | 输出核对与分层验收 |
| [notes.md](notes.md) | 个人复盘 |

## 运行

在仓库根目录激活环境后执行，见[项目 README](../../README.md)。

```powershell
python lessons/12-sets/01_set_ops_demo.py
python lessons/12-sets/02_set_edit_demo.py
python lessons/12-sets/03_agent_sets_demo.py  # 选读
python -m pytest lessons/12-sets
python -m pytest lessons/12-sets -m basic
python -m pytest lessons/12-sets -m advanced
```

## 要点

### 1. 创建、去重与元素限制

集合是存放不重复元素的无序容器。普通 `set` 可增删。非空时用 `{1, 2, 3, 4}`，已有可迭代对象时用 `set([4, 5, 6, 7])`。字符串按字符拆开，`sorted(set("hello"))` 得到 `['e', 'h', 'l', 'o']`。传入字典取键，例如 `set({"a": 10, "b": 20})` 得到 `{"a", "b"}`，只取值用 `set(scores.values())`。空集合写 `set()`，`{}` 是空字典。

**【补充】去重前先确定输出顺序。** 对 `numbers = [3, 1, 2, 3, 2, 4]`，只做成员判断用 `set(numbers)`，要升序列表用 `sorted(set(numbers))`，要保留首次出现顺序用 `list(dict.fromkeys(numbers))`，得到 `[3, 1, 2, 4]`。字典先用每个值建键，重复键不改变位置，再取键组成列表。Python 3.7 起保证字典插入顺序。

两种去重都要求元素可哈希，即哈希值在对象生命周期内稳定，且相等对象的哈希值相同。`{1, 3.14, "Python", (1, 2)}` 有 4 项。元组的每项都要可哈希。把列表、字典或普通集合放进去会抛 `TypeError`，例如 `{[1, 2], [3, 4]}`。嵌套集合可用 `frozenset`。

### 2. 集合运算

设 `a = {1, 2, 3, 4}`，`b = {3, 4, 5, 6}`。以下都返回新集合，最后一列按升序展示。

| 运算 | 运算符 | 方法 | 含义 | 排序后 |
| --- | --- | --- | --- | --- |
| 并集 | `a \| b` | `a.union(b)` | 两边合起来去重 | [1, 2, 3, 4, 5, 6] |
| 交集 | `a & b` | `a.intersection(b)` | 两边都有 | [3, 4] |
| 差集 | `a - b` | `a.difference(b)` | 只在左边 | [1, 2] |
| 对称差集 | `a ^ b` | `a.symmetric_difference(b)` | 恰好在一边 | [1, 2, 5, 6] |

【补充】两个集合直接用运算符。判断缺少哪些权限时，把必需权限放左边，写 `required - granted`。若 granted 是列表，直接写 `required.difference(granted)`，省去手动转集合。交换左右会得到多授予的权限。

### 3. 集合推导式

`{表达式 for 变量 in 可迭代对象 if 条件}` 逐项取值，先判断可选条件，再计算表达式并去重。只去重用 `set(items)` 即可。需要转换或过滤时才写推导式，如 `{x * x for x in range(1, 6)}`。Demo 01 还展示了过滤字符后多个 r 如何合成一项。

### 4. 基本操作

1. **添加**。把一个标签整体加入用 `tags.add("ui")`，把多个标签逐项加入用 `tags.update(["ui", "web"])`。传字典默认取键，取值用 `tags.update(mapping.values())`，值也得可哈希。
2. **移除**。先决定缺失是否意味着数据异常。

| 方法 | 作用 | 元素不存在时 |
| --- | --- | --- |
| `s.remove(x)` | 删除必须存在的指定项 | 抛 `KeyError` |
| `s.discard(x)` | 确保指定项不在集合里 | 无操作，无需先判断 |
| `s.pop()` | 移除并返回任意一项，不保证首项或等概率随机 | 空集抛 `KeyError` |

3. **计数**。重复添加已有站点后，`len(sites)` 仍为 3。
4. **清空**。`s.clear()` 使原集合变为 `set()`，长度为 0，所有别名都能观察到。
5. **成员判断**。`x in s` 和 `x not in s` 返回布尔值。哈希表查找平均为 O(1)，即通常无需逐项扫描，最坏情况仍可能退化。
6. **比较**。设 `a = {1, 2}`、`b = {1, 2, 3, 4}`、`c = {5, 6}`。

| 方法 | 作用 | 等价判断 | 结果 |
| --- | --- | --- | --- |
| `a.issubset(b)` | a 的每一项都在 b 中 | `a <= b` | True |
| `b.issuperset(a)` | b 包含 a 的所有项 | `b >= a` | True |
| `a.isdisjoint(c)` | a 与 c 没有公共项 | `not (a & c)` | True |

【补充】允许两边相等时用 `<=`、`>=`。真子集 `<` 和真超集 `>` 还要求两边不相等。比较依据是成员关系，`{9} < {1, 2}` 为假。只关心有无重叠时优先用 `isdisjoint`，无需构造交集。

### 5. 不可变集合与使用注意事项

`frozenset` 也无序、去重，支持只读集合运算，没有 `add`、`remove`、`update` 等修改方法。它可作字典键或集合元素，例如 `{frozenset({1, 2}), frozenset({3, 4})}` 有两项。

集合可以用 `for` 遍历，但不能依赖遍历次序，也不支持 `s[0]` 或 `s[1:3]`。需要索引或插入顺序时优先用列表。`True` 与 `1` 相等，放进集合只占一项。展示时可用 `sorted`，整数和字符串直接混排会抛 `TypeError`。若按文本排序有意义，用 `key=str`，此时 10 会排在 2 前面。

### 6. 集合内置方法完整列表

见[按原文顺序排列的 18 项速查表](functions.md#集合内置方法完整列表)。需要保留输入时用返回新集合的方法。想让所有别名同步看到变化时用 `update` 或以 `_update` 结尾的方法，它们返回 `None`。

## 【补充】什么时候用原地运算符

已有两个集合，且希望别名也观察到修改时，可以用下表的写法。若右侧是列表、元组等普通可迭代对象，直接用方法。需要保留原集合时用第 2 节的非原地运算。

| 对可变集合 s 的操作 | 右侧为集合时 | 方法写法 |
| --- | --- | --- |
| 合并 | `s \|= other` | `s.update(other)` |
| 只留共有项 | `s &= other` | `s.intersection_update(other)` |
| 移除指定项 | `s -= other` | `s.difference_update(other)` |
| 已有则删，缺失则加 | `s ^= other` | `s.symmetric_difference_update(other)` |

## 【补充】Agent 实践（选读）

通用判断见[Pythonic 写法与取舍](../../README.md#pythonic-写法与取舍)。

[Demo 03](03_agent_sets_demo.py) 使用四条调用记录。先预测 GPT 调用了几次、用过几种工具，再判断哪部分数据能去重。重复调用同一工具仍产生独立记录，不能把整个记录列表转成集合来统计用量。

### 1. 会话能改哪些配置

`config.copy()` 只复制最外层。若直接在副本的工具集合里添加 `"browser"`，原配置也会变化。JS 的 `{...config}` 和 `[...items]` 分别类似字典、列表的浅拷贝。

对照[复制范围的选择](../../README.md#如何选择复制范围)，观察 Demo 中的两份副本。

- `local` 依次复制了 config、options 和 tools。添加 `"draw"` 只影响副本，但 memory 仍与原配置共享。
- `session` 用 `deepcopy(config)` 隔离整份配置。添加 `"browser"` 并关闭记忆后，原配置的工具和记忆开关都保持不变。

Demo 中工具名无顺序要求。若工具顺序决定执行优先级，应保留列表。

### 2. 模型第一次出现时如何建组

从[第 11 章](../11-dictionaries/README.md)的共享初值问题出发，`dict.fromkeys(models, set())` 会让所有模型指向同一集合。已知全部模型时可用 `{model: set() for model in models}`。

模型随记录出现时，参考[缺键初始化方式](../../README.md#如何选择缺键初始化方式)。Demo 先用 `if model not in manual` 显式建组，再用 `defaultdict(set)` 得到相同结果。若已有普通字典，也可以用 `groups.setdefault(model, set()).add(tool)`，但模型已存在时仍会创建临时空集合。

工厂是缺键时才调用的无参可调用对象。传 `set`，让每个新键得到独立集合。传 `set()` 会立刻创建集合，它不能被调用。

| 工厂 | 缺键初值 | 适用场景 |
| --- | --- | --- |
| `list` | `[]` | 按顺序保留每次调用 |
| `dict` | `{}` | 保存各模型的状态明细 |
| `int` | `0` | 累加消耗 |
| `set` | `set()` | 只关心用过哪些工具 |

**查询也可能改变报表。** 在空的 `defaultdict(set)` 上，`groups.get("GPT")` 得到 `None`，长度仍是 0。换成 `groups["GPT"]` 就写入空集合，长度变成 1。只想知道是否出现过时用 `"GPT" in groups`。导出 `dict(groups)` 可以去掉外层自动建组行为，里面的集合仍然共享。

### 3. 后端新增状态时会发生什么

若 `stats` 只预置 success、failed、tokens，直接执行 `stats[status] += 1` 有两种风险。遇到 timeout 会抛 `KeyError`，遇到 tokens 却会把计数加到用量上。一次消耗 100 的调用就会被记为 101。

| 接口约定 | 处理办法 | 代价 |
| --- | --- | --- |
| 只允许已知状态 | 用 `status not in {"success", "failed"}` 判断，遇到未知值显式拒绝 | 新状态上线前需同步更新规则 |
| 看板列固定 | 预置 other，将未知状态归入该项 | 丢失未知状态的细分信息 |
| 需要保留新增状态 | 用独立的 `statuses` 字典存计数，外层 `tokens` 只存消耗 | 展示层要能处理动态键 |

Demo 采用第三种。普通函数 `create_counts` 在每个新模型首次出现时返回一份计数表。GPT 有 3 次调用、2 种工具，其中状态名 `"tokens"` 出现 1 次，实际总量是 200。读取 `summary["GPT"]["statuses"]["tokens"]` 和 `summary["GPT"]["tokens"]` 时，路径已经说明各自的含义。

示例假设记录格式已校验。处理外部数据时，仍需核对字段类型、允许的状态和消耗范围。详见[标准库速查](functions.md#补充agent-示例中的标准库)。

## 【补充】和 JS 的差异

| 需求 | JS / TS | Python |
| --- | --- | --- |
| 保序去重 | `[...new Set(xs)]` | `list(dict.fromkeys(xs))` |
| 判断成员、计数 | `s.has(x)`、`s.size` | `x in s`、`len(s)` |
| 添加与删除 | `add` 可链式调用，`delete` 返回布尔值 | `add`、`discard` 成功时返回 `None` |
| 区分布尔值和数字 | `new Set([true, 1]).size` 为 2 | `len({True, 1})` 为 1 |

## 【补充】原教程勘误与不推荐写法

- 原文说 `update` 接收一个或多个输入。Python 3.11 也允许 `s.update()`，无变化，返回 `None`。实际使用时传入需要合并的数据即可。
- 原文方法表末尾的 `len` 是内置函数，写 `len(s)`。展示类型的部分输出含 HTML 转义，实际显示为 `<class 'set'>`、`<class 'dict'>`、`<class 'frozenset'>`。
