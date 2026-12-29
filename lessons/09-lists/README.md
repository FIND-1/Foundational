# 第 9 章 · Python3 列表

学习模式：Delta Learning（差异学习）

阅读材料：[菜鸟教程本地原文](../../source/09-lists.html)

## 学习步骤

1. 读完「列表比较」，运行 [Demo 01](01_list_ops_demo.py)。预测负下标、删除后的位置和列表比较结果，再观察同一个列表被两个变量引用时的行为。
2. 按原文顺序浏览内置函数与方法表，运行 [Demo 02](02_list_methods_demo.py)。着重区分按值查找和删除、按位置操作，以及哪些调用会改动原列表。
3. 独立完成[基础练习](exercises_09.py)，再按需选做进阶题。环境及通用验收说明见[项目 README](../../README.md)。

## 知识点比对

| 分级 | 学习范围 |
| --- | --- |
| 已掌握 | 列表字面量、索引、切片、拼接、重复、嵌套读取及元素赋值见[第 2 章列表 Demo 第 1～3 节](../02-basic-data-types/03_list_tuple_demo.py)。成员判断与身份比较见[第 6 章](../06-operators/README.md)。 |
| 已接触待巩固 | [第 2 章速查](../02-basic-data-types/functions.md)讲过 `list()`、`append()` 和 `sorted()`。本章对照整项追加、逐项追加和原地排序。 |
| 新增知识 | `del` 删除列表项、`+=` 的原地行为、列表按内容和顺序比较、按值与按位置删除、排序与浅拷贝的边界。 |
| 拓展知识 | `operator.eq`、带 `key` 的极值查询、按下标范围查找、列表重复时的共享引用、列表推导式。 |

## 学习验收标准

- [ ] 未开始
- [ ] 阅读完成
- [ ] 示例理解完成：能解释 `append` 与 `extend` 的区别、删除方法的返回值、原地排序和浅拷贝的影响范围。
- [ ] 基础练习通过：独立完成，通过 `-m basic` 验证，并能解释方法选型。
- [ ] 进阶练习通过（可选）
- [ ] 本章完成

## 文件

| 文件 | 用途 |
| --- | --- |
| [01_list_ops_demo.py](01_list_ops_demo.py) | 删除、原地拼接、共享引用和列表比较 |
| [02_list_methods_demo.py](02_list_methods_demo.py) | 极值、查找、增删、重排、浅拷贝与推导式 |
| [functions.md](functions.md) | 查询签名、调用限制、返回值和异常 |
| [exercises_09.py](exercises_09.py) | 基础填空与可选函数题 |
| [test_demos_09.py](test_demos_09.py) / [test_exercises_09.py](test_exercises_09.py) | 示例自检与练习验收 |
| [notes.md](notes.md) | 个人复盘 |

## 运行

在仓库根目录执行。

```powershell
.\.venv\Scripts\python.exe lessons/09-lists/01_list_ops_demo.py
.\.venv\Scripts\python.exe lessons/09-lists/02_list_methods_demo.py
.\.venv\Scripts\python.exe -m pytest lessons/09-lists -m basic -v
.\.venv\Scripts\python.exe -m pytest lessons/09-lists -m advanced -v
.\.venv\Scripts\python.exe -m pytest lessons/09-lists
```

## 要点（按原文顺序）

### 创建、访问与更新

序列中的元素有位置，索引从 0 开始。列表用方括号包住以逗号分隔的元素，允许混合类型，例如 `['Google', 'Runoob', 1997, 2000]`。读取、切片、拼接、重复及下标赋值已在[第 2 章列表 Demo](../02-basic-data-types/03_list_tuple_demo.py)讲解。

以 `['red', 'green', 'blue', 'yellow', 'white', 'black']` 为例，正向前三项是 `red`、`green`、`blue`，用 `-1`、`-2`、`-3` 读取则得到 `black`、`white`、`yellow`。`[10, 20, 30, 40, 50, 60, 70, 80, 90][0:4]` 取前四项。对 `['Google', 'Runoob', 'Zhihu', 'Taobao', 'Wiki']`，`[1]` 取 `'Runoob'`，`[1:-2]` 从第二项开始，截止于倒数第二项之前，得到 `['Runoob', 'Zhihu']`。单个下标越界报 `IndexError`，切片边界超出长度时会截到合法范围。

对第一个例子执行 `sites[2] = 2001`，第三项由 `1997` 变为 `2001`。对 `['Google', 'Runoob', 'Taobao']` 调用 `append('Baidu')`，末尾增加一项 `'Baidu'`。更新与追加都作用于列表本身。

### 删除列表元素

对 `['Google', 'Runoob', 1997, 2000]` 执行 `del sites[2]` 得到 `['Google', 'Runoob', 2000]`，后面的项向前移。单下标越界会报 `IndexError`。`del sites[1:]` 按切片删除，可在一条语句中删掉一段。需要拿到被删元素时用 `pop`，只知道值时用 `remove`。

### 列表表达式

| Python 表达式 | 结果 | 含义 |
| --- | --- | --- |
| `len([1, 2, 3])` | `3` | 返回列表元素个数 |
| `[1, 2, 3] + [4, 5, 6]` | `[1, 2, 3, 4, 5, 6]` | 按顺序拼接到新列表 |
| `['Hi!'] * 4` | `['Hi!', 'Hi!', 'Hi!', 'Hi!']` | 按指定次数重复到新列表 |
| `3 in [1, 2, 3]` | `True` | 判断值是否在列表中 |
| `for x in [1, 2, 3]: print(x, end=" ")` | `1 2 3`，末尾还有一个空格 | 依次取出各项，`end=" "` 控制每次打印的结尾 |

### 列表截取与拼接

设 `L = ['Google', 'Runoob', 'Taobao']`。

| Python 表达式 | 结果 | 含义 |
| --- | --- | --- |
| `L[2]` | `'Taobao'` | 取第三项 |
| `L[-2]` | `'Runoob'` | 从右侧取倒数第二项 |
| `L[1:]` | `['Runoob', 'Taobao']` | 从第二项切到末尾，返回新列表 |

设 `squares = [1, 4, 9, 16, 25]`，执行 `squares += [36, 49, 64, 81, 100]` 后，得到 `[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]`。对普通列表，`+=` 会原地追加，其他指向同一列表的变量也能看到结果。`squares = squares + [...]` 则创建新外层列表并重新赋值。`+` 的右边也得是列表，`+=` 可以接收其他可迭代对象。

### 嵌套列表

设 `a = ['a', 'b', 'c']`、`n = [1, 2, 3]`，则 `x = [a, n]` 的内容是 `[['a', 'b', 'c'], [1, 2, 3]]`。`x[0]` 取到 `a` 引用的列表，`x[0][1]` 再取出 `'b'`。修改这个内层列表时，从 `a` 和 `x[0]` 都能看到。重复操作也复用元素引用，`[[0]] * 2` 只创建一个内层列表。

### 列表比较

`operator` 是 Python 标准库模块，提供常见运算符的函数形式。执行 `import operator` 后，可以用 `operator.eq(左值, 右值)` 执行 `左值 == 右值` 这个比较。模块随 Python 提供，无需安装。导入语法见[第 1 章第 6 节](../01-basic-syntax/03_io_import_demo.py)。

设 `a = [1, 2]`、`b = [2, 3]`、`c = [2, 3]`。`operator.eq(a, b)` 得到 `False`，`operator.eq(c, b)` 得到 `True`。可以直接写 `a == b` 和 `c == b`。两列表等长且对应元素相等时，`==` 得到 `True`，而 `c is b` 得到 `False`。大小比较按字典序看第一个不同的对应元素，例如 `[1, 9] < [2, 0]`。一方是另一方的前缀时，较短的排前面；遇到无法进行大小比较的对应值时会报 `TypeError`。

### 列表内置函数

| 序号 | 函数 | 含义与例子 |
| --- | --- | --- |
| 1 | `len(列表)` | 元素个数，`len([4, 2, 9])` 得到 `3` |
| 2 | `max(列表)` | 最大元素，`max([4, 2, 9])` 得到 `9` |
| 3 | `min(列表)` | 最小元素，`min([4, 2, 9])` 得到 `2` |
| 4 | `list(可迭代对象)` | 创建列表，例如 `list((4, 2, 9))` 得到 `[4, 2, 9]` |

### 列表方法

下表按原文顺序排列。各例从表中给出的初始列表独立执行。

| 序号 | 方法 | 含义及示例 |
| --- | --- | --- |
| 1 | `append(元素)` | 末尾追加一个对象。对 `[1]` 调用 `append([2, 3])` 后得到 `[1, [2, 3]]`。 |
| 2 | `count(值)` | 统计相等元素的个数，`[1, 2, 1].count(1)` 得到 `2`。 |
| 3 | `extend(可迭代对象)` | 依次追加其中每一项。对 `[1]` 调用 `extend([2, 3])` 后得到 `[1, 2, 3]`。 |
| 4 | `index(值[, 起点[, 终点]])` | 返回第一项匹配的原列表下标，`[1, 2, 1].index(1, 1)` 得到 `2`。未找到时报 `ValueError`。 |
| 5 | `insert(下标, 元素)` | 在指定位置前插入一项。对 `[1, 3]` 调用 `insert(1, 2)` 后得到 `[1, 2, 3]`。 |
| 6 | `pop(下标=-1)` | 删除并返回指定位置的元素，默认末项。对 `[1, 2]` 调用 `pop()` 返回 `2`，留下 `[1]`。 |
| 7 | `remove(值)` | 删除第一个相等的元素。对 `[1, 2, 1]` 调用 `remove(1)` 后得到 `[2, 1]`，缺值时报 `ValueError`。 |
| 8 | `reverse()` | 原地倒转顺序。`[3, 1, 2]` 倒转后为 `[2, 1, 3]`。 |
| 9 | `sort(*, key=None, reverse=False)` | 原地稳定排序。`[3, 1, 2]` 默认排为 `[1, 2, 3]`。键相同的元素保留相对顺序。 |
| 10 | `clear()` | 原地清空所有元素，例如 `[1, 2]` 变为 `[]`。 |
| 11 | `copy()` | 返回新的外层列表。`[[1], [2]].copy()` 返回与原列表共享内层对象的浅拷贝。 |

【补充】会改变列表的这些方法中，`pop` 返回删掉的项，其余返回 `None`。设 `items = [3, 1]`，`items.sort()` 会让原列表变成 `[1, 3]`。要同时显示原顺序和升序，直接用 `ordered = sorted(items)`，此时 `items` 仍为 `[3, 1]`。嵌套列表的复制见[如何选择复制范围](../../README.md#如何选择复制范围)。[Python 3.11 列表方法](https://docs.python.org/3.11/tutorial/datastructures.html#more-on-lists)

【补充】列表推导式把遍历、可选筛选和计算放在一个表达式中。`[n * n for n in [1, 2, 3, 4] if n > 2]` 先按顺序取 `n`，保留大于 2 的项，再计算平方，得到 `[9, 16]`。它创建新外层列表，直接收集内层对象时仍会保留其引用。

## 【补充】和 JS/TS 的差异

| 操作 | Python | JS/TS |
| --- | --- | --- |
| 负下标与越界 | `items[-1]` 读取末项，越界报 `IndexError` | `items.at(-1)` 读取末项，越界是 `undefined` |
| 按位置删除 | `del items[i]` 会缩短列表 | `items.splice(i, 1)` 会缩短数组，`delete items[i]` 会留下空槽 |
| 追加多项 | `items.extend(more)` 返回 `None` | `items.push(...more)` 返回新长度 |
| 按值查找 | `items.index(value)` 未找到时报 `ValueError` | `items.indexOf(value)` 未找到时返回 `-1` |
| 比较列表 | `[2, 3] == [2, 3]` 为 `True` | `[2, 3] === [2, 3]` 为 `false` |
| 数字排序 | `items.sort()` 默认按数字大小排序，返回 `None` | `items.sort((a, b) => a - b)` 显式按数字排序，返回原数组 |
| 浅拷贝 | `items.copy()` 或 `items[:]` 创建新外层列表 | `items.slice()` 或 `[...items]` 创建新外层数组 |

## 【补充】原教程勘误与不推荐写法

- 教程把列表切片说成「截取字符」。列表切片取的是元素，输出为新列表。
- 教程笼统地说有「6 个序列的内置类型」。Python 3.11 文档将 `list`、`tuple`、`range` 列为基础序列类型，并单列文本序列和二进制序列。理解有序、可索引等操作即可。[Python 3.11 序列类型](https://docs.python.org/3.11/library/stdtypes.html#sequence-types-list-tuple-range)
- 列表比较可直接用 `==`，在需要把比较操作当函数传递时可使用 `operator.eq`。[Python 3.11 operator](https://docs.python.org/3.11/library/operator.html#operator.eq)
- `list()` 和 `extend()` 都接收可迭代对象，还可以读取字符串、元组等。例如 `list('ab')` 得到 `['a', 'b']`。[Python 3.11 可变序列](https://docs.python.org/3.11/library/stdtypes.html#mutable-sequence-types)
- 示例里的变量 `list` 会覆盖当前作用域里的内置名称，课程示例使用 `sites` 或 `items`。
