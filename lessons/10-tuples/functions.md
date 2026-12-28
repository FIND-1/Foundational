# 第 10 章 · 函数与方法速查

- [第 1 章](../01-basic-syntax/functions.md)已讲 `len()`、`print()`、`type()`。
- [第 2 章](../02-basic-data-types/functions.md)已讲 `list()`、`sorted()` 和列表的 `append()`。
- [第 3 章](../03-type-conversion/functions.md#必会tuple)已讲 `tuple(iterable=(), /)`。
- [第 6 章](../06-operators/functions.md)已讲 `id()`。
- [第 8 章](../08-strings/functions.md)已讲 `range()`。
- [第 9 章](../09-lists/functions.md)已讲 `min()`、`max()` 和列表版本的 `count()`、`index()`。

## 【必会】`enumerate()`

- 签名为 `enumerate(iterable, start=0)`。必填的 `iterable` 是可迭代对象，`start` 是可选的整数编号起点，默认 0，可为负数。两者都可用位置或关键字传入，`start` 也接受支持整数索引的对象。
- 返回 `enumerate` 迭代器，每轮产生一个 `(编号, 元素)` 元组。编号每轮加 1，改变 `start` 只影响编号。不可迭代的输入或不支持整数索引的起点会抛 `TypeError`。迭代器耗尽后再次遍历没有元素。
- `list(enumerate(('ui', 'api'), start=1))` 得到 `[(1, 'ui'), (2, 'api')]`。JS 数组的 `entries()` 也逐项给出下标和值，编号从 0 开始，产出的是数组。 [Python 3.11 enumerate](https://docs.python.org/3.11/library/functions.html#enumerate)

## 【了解】`sum()`

- 签名为 `sum(iterable, /, start=0)`。必填的 `iterable` 仅限位置传入，通常是数值序列。可选的 `start` 默认为整数 0，可按位置或关键字指定。
- 从 `start` 开始按顺序相加，返回累加结果，类型取决于参与运算的值。比如整数得到 `int`，含浮点数通常得到 `float`。空输入返回 `start`。输入不可迭代、值不能相加，或 `start` 是字符串、`bytes` 或 `bytearray` 时抛 `TypeError`。
- `sum((1, 2, 3))` 得到 `6`，`sum((1, 2, 3), start=10)` 得到 `16`。JS 数值数组可用 `values.reduce((acc, x) => acc + x, 10)` 指定初值。 [Python 3.11 sum](https://docs.python.org/3.11/library/functions.html#sum)

## 【了解】`any()`、`all()`

- 签名为 `any(iterable, /)` 和 `all(iterable, /)`。各接收一个必填位置参数 `iterable`。按照 Python 真值规则依次检查元素，返回 `bool`。
- `any((0, 1, 0))` 找到第一个真值就返回 `True`，空输入返回 `False`。`all((1, 0, 2))` 找到第一个假值就返回 `False`，空输入返回 `True`。不可迭代的输入抛 `TypeError`，迭代或真值判断产生的异常会传播。
- 对应 JS 数组的 `some(Boolean)` 和 `every(Boolean)`。注意 `any(([],))` 为 `False`，JS 的 `[[]].some(Boolean)` 为 `true`。 [Python 3.11 any](https://docs.python.org/3.11/library/functions.html#any) · [Python 3.11 all](https://docs.python.org/3.11/library/functions.html#all)

## 【必会】`tuple.count()`

- 签名为 `items.count(value, /)`，`value` 是必填的位置参数。返回与目标匹配的元素个数，类型为 `int`。无匹配返回 0，比较时的异常会传播。按关键字传入或参数数量不对会抛 `TypeError`。
- `('ui', 'api', 'ui').count('ui')` 得到 `2`。对同样的字符串数组，JS 可用 `items.filter(item => item === 'ui').length`。 [Python 3.11 序列操作](https://docs.python.org/3.11/library/stdtypes.html#common-sequence-operations)

## 【必会】`tuple.index()`

- 签名为 `items.index(value, start=0, stop=sys.maxsize, /)`。三个参数仅限位置。`value` 必填，范围参数可省略。起点包含、终点排除，默认搜索整个元组。范围支持负下标和越界裁剪。边界须为整数或支持整数索引的对象。
- 返回首个匹配在原元组中的下标，类型为 `int`。查无匹配抛 `ValueError`。范围类型不正确、参数数量错误或使用关键字会抛 `TypeError`。元素比较本身抛出的异常会传播。
- `('ui', 'api', 'ui').index('ui')` 得到 `0`。【了解】限制范围用 `('ui', 'api', 'ui').index('ui', 1, 3)`，结果是原元组下标 `2`。JS 数组的 `indexOf()` 可给起点，找不到返回 `-1`，没有终点参数。只检查是否存在时用 `value in items`。 [Python 3.11 序列操作](https://docs.python.org/3.11/library/stdtypes.html#common-sequence-operations)
