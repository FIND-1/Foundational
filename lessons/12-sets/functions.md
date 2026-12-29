# 第 12 章 · 集合速查

创建与计数见[第 1 章](../01-basic-syntax/functions.md)的 `set()`、`len()`。排序见[第 2 章](../02-basic-data-types/functions.md)，不可变集合见[第 3 章](../03-type-conversion/functions.md)，`range()` 见[第 8 章](../08-strings/functions.md)，保序去重用的 `dict.fromkeys()` 和取值用的 `values()` 见[第 11 章](../11-dictionaries/functions.md)。

## 集合内置方法完整列表

按原文表格顺序排列。每行独立从 `s = {1, 2}` 开始。写「原地」的行展示调用后 s 的内容，除 `pop()` 外原地方法都返回 `None`。其他行展示返回值，原集合保持不变。

- `elem` 为必填的单个元素，通常须可哈希。`other` 为必填的一个可迭代对象，`*others` 接受零到多个可迭代对象，均只按位置传入，没有关键字参数。无参方法的括号留空。
- 参数数量不符、按关键字调用、需要迭代却传整数或尝试加入不可哈希元素，均抛 `TypeError`。例如 `s.add([3])` 失败，`s.update([3])` 成功。查询、`remove` 和 `discard` 可用普通集合匹配等值的 `frozenset`，列表仍会报错。
- 多个输入时，并集纳入所有输入，差集排除任一输入中出现的元素，交集要求每个输入都有。省略所有 `*others` 时，返回集合的方法返回等值副本，原地方法不改变内容。

| 调用（Python 3.11） | 作用与返回类型 | 独立示例 |
| --- | --- | --- |
| 【必会】`s.add(elem, /)` | 原地添加单项，已有则不变 | `s.add(3)` 后为 `{1, 2, 3}` |
| 【必会】`s.clear()` | 原地清空 | `s.clear()` 后为 `set()` |
| 【必会】`s.copy()` | 浅拷贝，返回独立的 `set`，元素本身不复制 | `s.copy() is s` → `False` |
| 【必会】`s.difference(*others)` | 返回差集 `set` | `s.difference([2], [3])` → `{1}` |
| 【了解】`s.difference_update(*others)` | 原地删除任一输入包含的项 | `s.difference_update([1])` 后为 `{2}` |
| 【必会】`s.discard(elem, /)` | 原地删除，缺失也成功 | `s.discard(3)` 后仍为 `{1, 2}` |
| 【必会】`s.intersection(*others)` | 返回交集 `set` | `s.intersection([2, 3])` → `{2}` |
| 【了解】`s.intersection_update(*others)` | 原地只留所有输入共有项 | `s.intersection_update([2])` 后为 `{2}` |
| 【必会】`s.isdisjoint(other, /)` | 无公共项时返回 `True`，类型为 `bool` | `s.isdisjoint([3])` → `True` |
| 【必会】`s.issubset(other, /)` | s 全部包含于输入时为真，返回 `bool` | `s.issubset([1, 2])` → `True` |
| 【必会】`s.issuperset(other, /)` | s 包含输入的全部项时为真，返回 `bool` | `s.issuperset([1])` → `True` |
| 【了解】`s.pop()` | 原地取走并返回任意一项，类型同该项，空集抛 `KeyError` | `s.pop()` → 整数 1 或 2 |
| 【必会】`s.remove(elem, /)` | 原地删除，缺失抛 `KeyError` | `s.remove(2)` 后为 `{1}` |
| 【了解】`s.symmetric_difference(other, /)` | 返回恰好一侧有的项组成的 `set` | `s.symmetric_difference([2, 3])` → `{1, 3}` |
| 【了解】`s.symmetric_difference_update(other, /)` | 原地改为对称差集 | `s.symmetric_difference_update([2, 3])` 后为 `{1, 3}` |
| 【必会】`s.union(*others)` | 返回并集 `set` | `s.union([2, 3])` → `{1, 2, 3}` |
| 【必会】`s.update(*others)` | 原地合并各输入 | `s.update([3], (4,))` 后为 `{1, 2, 3, 4}` |
| 【必会】`len(s, /)` | 内置函数，必填一个有长度的对象，返回元素数 `int`，对象无长度抛 `TypeError` | `len(s)` → `2` |

【补充】JS 用 `s.size` 计数，`s.add(3)` 返回集合本身，`s.delete(3)` 返回是否删除成功。Python 不要把这些原地修改的返回值赋回 s。表中只读方法也适用于 `frozenset`，此时集合结果为 `frozenset`，浅拷贝可能复用原对象。参见 [Python 3.11 集合类型](https://docs.python.org/3.11/library/stdtypes.html#set-types-set-frozenset)。

## 【补充】Agent 示例中的标准库

### 【了解】[copy.deepcopy](https://docs.python.org/3.11/library/copy.html#copy.deepcopy)

`deepcopy(x, memo=None)` 递归复制对象中需要复制的部分，返回复制结果，普通容器保持原类型。必填的 `x` 是源对象。可选的 `memo` 是本轮复制的记录字典，默认 `None` 时自动建立，用来处理循环引用和重复引用。两者都可按位置或关键字传入。CPython 3.11 的签名还显示内部参数 `_nil=[]`，业务代码不传。

`deepcopy({"tools": {"search"}})` 得到带独立工具集合的字典。若两个字段原本指向同一个列表，深拷贝后通常仍共同指向同一个新列表。不可变值可能复用原对象。文件句柄等无法复制的对象可抛 `TypeError`，自定义复制逻辑也可能抛异常。JS 的 `structuredClone` 对普通数据用途相近，支持的类型和复制规则有差异。

### 【了解】[collections.defaultdict](https://docs.python.org/3.11/library/collections.html#collections.defaultdict)

构造形式如下，`mapping` 和 `pairs` 二选一。

```python
defaultdict(default_factory=None, /, **kwargs)
defaultdict(default_factory, mapping, /, **kwargs)
defaultdict(default_factory, pairs, /, **kwargs)
```

- 返回 `dict` 子类实例。首个位置参数是无参可调用对象或 `None`，省略时为 `None`。传初始映射或键值对序列时必须先占好工厂位置，如 `defaultdict(None, {"GPT": 1})`。
- 可选的 `mapping` 是初始映射，`pairs` 是每项恰有两个成员的可迭代对象。额外关键字作为字符串键写入，同名时覆盖初值。注意 `defaultdict(default_factory=set)` 只是添加名为 `"default_factory"` 的键，未配置工厂。
- `groups = defaultdict(set)` 后，`groups["GPT"].add("search")` 首次为该键创建集合。只有下标读取缺键时会调用工厂、写入并返回结果。若工厂为 `None` 则抛 `KeyError`。JS 的 `Map.get` 和这里的 `get` 都不会自动建组。
- 传入 `set()` 等既不是 `None` 又不可调用的对象会抛 `TypeError`。工厂要求参数时在缺键调用时抛 `TypeError`，其他工厂异常直接传播。不可哈希的键会抛 `TypeError`，初始键值对长度错误会抛 `ValueError`。
