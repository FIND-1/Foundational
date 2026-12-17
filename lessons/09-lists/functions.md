# 第 9 章 · 列表函数速查

- [第 1 章](../01-basic-syntax/functions.md)已讲 `len()`、`print()`。
- [第 2 章](../02-basic-data-types/functions.md)已讲 `list()`、`list.append()`、`sorted()`。前两种用法分别可见 `list((1, 2))` 和 `items.append([2, 3])`，后者把整个列表放在一个新位置。需要生成排序后的新列表时用 `sorted(items)`。

以下列出本章新增 API 的绑定后签名，调用时用列表对象代入 `items`。

## 【了解】`operator.eq()`

`operator.eq(a, b, /)` 对两个必填的位置参数执行 `a == b`。普通列表比较返回 `bool`，元素自定义的比较可能传播异常。对任意对象调用时返回该比较的结果，自定义对象可返回其他类型。

- 示例（先 `import operator`）：`operator.eq([2, 3], [2, 3])` → `True`。
- JS/TS：两份独立数组使用 `===` 得到 `false`。要比较元素内容需逐项比较。
- 日常直接写 `a == b`，需要函数形式时用 `operator.eq`。[Python 3.11 operator](https://docs.python.org/3.11/library/operator.html#operator.eq)

## 【必会】`max()`、`min()`

两者分别返回最大和最小**元素本身**。相同极值有多个时返回先遇到的元素。

```text
max(iterable, /, *, key=None)
max(iterable, /, *, default, key=None)
max(arg1, arg2, /, *args, key=None)
min(iterable, /, *, key=None)
min(iterable, /, *, default, key=None)
min(arg1, arg2, /, *args, key=None)
```

- 【必会】提供一个必填的位置参数 `iterable`。例如 `max([4, 2, 9])` → `9`，`min([4, 2, 9])` → `2`。未指定 `default` 时，空可迭代对象会引发 `ValueError`。
- 【了解】`arg1`、`arg2` 是至少两个必填的位置参数，可再给任意数量的位置参数，例如 `min(4, 2, 9)` → `2`。这种形式不支持 `default`。
- 【了解】`key` 仅限关键字，可选，默认 `None` 时直接比较元素。也可传入接收一个元素并返回比较依据的函数，例如 `max(['xx', 'aaa'], key=len)` → `'aaa'`。仅传入一个可迭代对象时可指定关键字 `default`，空输入返回该值本身，例如 `min([], default=None)` → `None`。`default` 省略时没有默认返回值。
- 常见异常：唯一位置参数不可迭代、比较值无法比较、关键字用法不合签名或 `key` 在被调用时不可调用，都会引发 `TypeError`。比较期间抛出的异常会传播。
- JS/TS：数字数组可以用 `Math.max(...values)` 或 `Math.min(...values)`，空数组展开后分别返回 `-Infinity` 和 `Infinity`。
- 只取极值时直接用 `max` 或 `min`，无需先排序。[Python 3.11 max](https://docs.python.org/3.11/library/functions.html#max) · [Python 3.11 min](https://docs.python.org/3.11/library/functions.html#min)

## 【必会】查询、插入和删除

| Python 3.11 签名 | 参数、返回值与异常 | 基础示例及 JS/TS 对照 |
| --- | --- | --- |
| `items.count(value, /)` | `value` 为必填位置参数，按相等比较计数，返回 `int`，无匹配返回 `0`。比较本身抛出的异常会传播。 | `[1, 2, 1].count(1)` → `2`。JS 可用 `items.filter(x => x === 1).length`。 |
| `items.extend(iterable, /)` | `iterable` 为必填位置参数，将其中各项追加到原列表，返回 `None`。不可迭代时引发 `TypeError`，迭代中途异常会传播，已追加的项会留在列表中。 | `[1]` 执行 `extend((2, 3))` 后是 `[1, 2, 3]`。JS 的 `items.push(...more)` 返回新长度。 |
| `items.index(value, start=0, stop=sys.maxsize, /)` | `value` 必填，`start` 与 `stop` 可选，三者均为位置参数。`start` 包含，`stop` 排除，省略时检索到末尾，可用负下标。边界须为整数或支持整数索引的对象。返回首个匹配在原列表中的下标 `int`，找不到报 `ValueError`，边界类型不支持时报 `TypeError`。 | `[1, 2, 1].index(1)` → `0`；`[1, 2, 1].index(1, 1, 3)` → `2`。JS `indexOf` 未找到时返回 `-1`，没有停止下标参数。只检查是否存在时优先写 `value in items`。 |
| `items.insert(index, object, /)` | `index` 和 `object` 必填且仅限位置。在指定下标前插入一个对象，下标按类似切片的规则调整，普通范围内的超界值落在两端。返回 `None`，下标类型不支持整数索引时报 `TypeError`，超出平台下标可表示范围时报 `OverflowError`。 | `[1, 3]` 执行 `insert(1, 2)` 后是 `[1, 2, 3]`。JS `items.splice(1, 0, 2)` 返回被删除的空数组。 |
| `items.pop(index=-1, /)` | `index` 仅限位置，可省略，默认 `-1`，支持负下标。原地删除并返回元素本身。空列表或越界报 `IndexError`，不支持整数索引的类型报 `TypeError`。 | `[1, 2]` 执行 `pop()` 返回 `2` 并留下 `[1]`。JS `pop()` 只删末项，空数组时返回 `undefined`。 |
| `items.remove(value, /)` | `value` 为必填位置参数，删除第一个相等的元素，返回 `None`，找不到时报 `ValueError`。比较抛出的异常会传播。 | `[1, 2, 1]` 执行 `remove(1)` 后是 `[2, 1]`。JS 可用 `indexOf` 找到位置，确认下标非负后调用 `splice`。 |

`index` 的范围查找属于【了解】。需要保留删除项时选 `pop`，持有目标值时选 `remove`，只有下标且无需返回值时可用 `del items[i]`。

## 【必会】`reverse()`、`sort()`、`clear()`、`copy()`

| Python 3.11 签名 | 参数、返回值与异常 | 基础示例及 JS/TS 对照 |
| --- | --- | --- |
| `items.reverse()` | 无参数，原地倒序并返回 `None`。传入参数引发 `TypeError`。 | `[3, 1, 2]` 倒序后是 `[2, 1, 3]`。JS `reverse()` 返回原数组；Python 需要新列表时可用 `items[::-1]`。 |
| `items.sort(*, key=None, reverse=False)` | 两个参数均可选且仅限关键字。默认直接比较元素并升序；`key` 可传接收一个元素的函数并比较其返回值，`reverse=True` 改为降序。排序稳定，原地修改并返回 `None`。位置传参、比较值无法比较或 `key` 在被调用时不可调用时引发 `TypeError`。排序出错时列表可能已被部分重排。 | `[10, 2, 1]` 调用默认排序后是 `[1, 2, 10]`。JS 通常写 `items.sort((a, b) => a - b)`，返回原数组。 |
| `items.clear()` | 无参数，原地移除所有元素并返回 `None`。传入参数引发 `TypeError`。 | `[1, 2]` 清空后是 `[]`，其他指向同一列表的变量也能看到。JS 可设 `items.length = 0`。 |
| `items.copy()` | 无参数，返回新外层 `list`，各项仍引用原有元素。传入参数引发 `TypeError`。 | `[[1]].copy()` 的外层可单独增删，内层 `[1]` 共享。JS 的 `items.slice()` 与 `[...items]` 有同类行为。 |

`sort(key=...)` 属于【了解】。例如 `names.sort(key=len, reverse=True)` 按长度从大到小排，等长项保持原相对顺序。需要保留原列表的顺序时，使用已学过的 `sorted(names, key=len, reverse=True)`。[Python 3.11 list.sort](https://docs.python.org/3.11/library/stdtypes.html#list.sort)
