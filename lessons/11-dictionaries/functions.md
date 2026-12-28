# 第 11 章 · 字典函数速查

[第 1 章](../01-basic-syntax/functions.md)与[第 2 章](../02-basic-data-types/functions.md)收录 `len`、`str`、`type`、`dict` 和常用读取方法。以下用 `d` 表示字典实例，各行示例独立从 `d = {'a': 1}` 开始。所有以键查找或写入的操作都要求键可哈希，列表作键抛 `TypeError`。

## 读取与视图

【必会】`key in d` 检查键是否存在，返回 `bool`。`'a' in d` 为 `True`，`1 in d` 为 `False`。值为 `None` 的键依然存在。JS 的 `map.has(key)` 也检查键，普通对象可用 `Object.hasOwn(obj, key)`。

| Python 3.11 签名 | 用途、参数与返回值 | 示例与边界 |
| --- | --- | --- |
| 【必会】`d.get(key, default=None, /)` | 必填键，可选缺省值。返回原值或缺省值，类型随值而定 | `d.get('b', 0)` 返回 `0`，不写入。已有 `None` 时仍返回 `None` |
| 【必会】`d.items()` | 无参数，返回由二元组组成的动态 `dict_items` 视图 | `list(d.items())` 得到 `[('a', 1)]` |
| 【必会】`d.keys()` | 无参数，返回动态 `dict_keys` 视图 | `list(d.keys())` 得到 `['a']` |
| 【必会】`d.values()` | 无参数，返回动态 `dict_values` 视图，保留重复值 | `list(d.values())` 得到 `[1]` |

三种视图传参或直接下标访问都报 `TypeError`。JS 的 `Object.entries/keys/values` 直接生成数组。Python 只在需要快照或下标时转成列表，快照仍共享嵌套对象。

## 复制、初始化与删除

| Python 3.11 签名 | 用途、参数与返回值 | 示例与边界 |
| --- | --- | --- |
| 【必会】`d.clear()` | 无参数，原地清空，返回 `None` | `d.clear()` 后 `d == {}`，空字典也可调用。传参报 `TypeError` |
| 【必会】`d.copy()` | 无参数，返回新的浅拷贝 `dict` | `d.copy() is d` 为 `False`。类似 JS 对象展开，传参报 `TypeError` |
| 【了解】`dict.fromkeys(iterable, value=None, /)` | 类方法。必填可迭代对象提供键，可选初值供所有键共享，返回新 `dict` | `dict.fromkeys('aba', 0)` 得 `{'a': 0, 'b': 0}`。输入不可迭代时报 `TypeError`。独立列表用循环逐个创建 |
| 【必会】`d.setdefault(key, default=None, /)` | 必填键，可选初值。命中返回旧值，缺键则插入并返回初值，类型随值而定 | `d.setdefault('b')` 返回 `None` 并写入 `'b'`。只读场景用 `get` |
| 【必会】`d.pop(key, /)`、`d.pop(key, default, /)` | 必填键，删除并返回旧值。第二种形式在缺键时返回指定默认值，类型随值而定 | `d.pop('a')` 返回 `1`。`d.pop('b')` 抛 `KeyError`，`d.pop('b', None)` 返回 `None`。JS 的 `Map.delete` 返回布尔值 |
| 【了解】`d.popitem()` | 无参数，按后进先出顺序删除并返回 `(键, 值)` 元组 | `d.popitem()` 得 `('a', 1)`。空字典报 `KeyError`，传参报 `TypeError` |

`get`、`fromkeys`、`setdefault` 和 `pop` 的参数都只能按位置传递。比如 `d.pop('b', default=0)` 会报 `TypeError`。

## 批量更新

`update` 把数据写入现有字典，返回 `None`。JS 的 `Object.assign(target, source)` 返回目标对象。

| 调用形式 | 参数和示例 |
| --- | --- |
| 【必会】`d.update(mapping, /, **kwargs)` | 位置参数为映射，按键读取对应值。`d.update({'a': 2, 'b': 3})` 后得到 `{'a': 2, 'b': 3}` |
| 【了解】`d.update(iterable, /, **kwargs)` | 位置参数逐项提供恰好两个元素，分别作键、值。`d.update([('a', 2)], a=3)` 后得到 `{'a': 3}` |
| 【了解】`d.update(**kwargs)` | 只给关键字或不传参数。`d.update(mode='dev')` 增加字符串键 `'mode'`，`d.update()` 保持原样 |

最多一个位置参数。`**kwargs` 表示可选的关键字条目，默认没有，最后写入。`d.update(other=3)` 写入键 `'other'`。位置参数过多、输入或其中某项不可迭代会报 `TypeError`，某项长度不等于 2 报 `ValueError`。出错前写入的条目可能保留。

[Python 3.11 官方字典参考](https://docs.python.org/3.11/library/stdtypes.html#dict)
