# 第 10 章 · Python3 元组

学习模式：Delta Learning（差异学习）

阅读材料：[菜鸟教程本地原文](../../source/10-tuples.html)

## 学习步骤

1. 读「创建元组」到「遍历元组」，运行 [Demo 01](01_tuple_ops_demo.py)。结合第 9 章的列表行为，预测 `+=` 后两个变量各自引用的内容。
2. 读「元组打包与解包」和「嵌套元组」，运行 [Demo 02](02_tuple_unpack_demo.py)。先观察赋值两边的星号，再看函数定义和调用中的星号。
3. 读剩余章节并运行 [Demo 03](03_tuple_usage_demo.py)。区分索引查找失败、内层列表修改和复合字典键这三个边界，再做[基础练习](exercises_10.py)。
4. 选做[进阶练习](exercises_10.py)，用函数解析变长路由、统计指定范围内的匹配项。

## 知识点比对

| 分级 | 学习范围 |
| --- | --- |
| 已掌握 | 字面量、空元组、单元素逗号、索引、切片、拼接、重复及内层列表可修改见[第 2 章第 4～7 节](../02-basic-data-types/03_list_tuple_demo.py)。容器互转见[第 3 章第 1～2 节](../03-type-conversion/03_containers_demo.py)。 |
| 已接触待巩固 | [第 6 章](../06-operators/README.md)的成员与身份比较、[第 9 章](../09-lists/README.md)的字典序和序列查找、[第 3 章](../03-type-conversion/03_containers_demo.py)的可哈希条件，本章各换一个元组场景。 |
| 新增知识 | 省略圆括号的打包、普通及扩展解包的数量规则、元组 `+=` 与删除名称、`enumerate()`、元组的 `count()` 和 `index()`。 |
| 拓展知识 | 嵌套解包、字面量展开、`*args`、调用时展开、函数返回元组，以及 `sum()`、`any()`、`all()` 的边界。 |

## 学习验收标准

- [ ] 阅读完成
- [ ] 理解检查完成：解释 `first, *rest, last = (1, 2)` 中 `rest` 的类型和值，比较列表和元组执行 `+=` 后别名所见的内容，再判断 `(1, [2])` 能否作字典键。
- [ ] 基础练习通过：独立解包、追加并查找元组元素，通过 `-m basic` 验证并说明选择的写法。
- [ ] 进阶练习通过（选做）：能解释边界输入的处理方式，并通过 `-m advanced` 验证。
- [ ] 本章完成

## 文件

| 文件 | 用途 |
| --- | --- |
| [01_tuple_ops_demo.py](01_tuple_ops_demo.py) | 逗号建元组、删除绑定、连接赋值、带编号遍历 |
| [02_tuple_unpack_demo.py](02_tuple_unpack_demo.py) | 解包、展开及函数参数 |
| [03_tuple_usage_demo.py](03_tuple_usage_demo.py) | 内置函数、查找、复合键及成组返回 |
| [functions.md](functions.md) | API 签名与调用边界 |
| [exercises_10.py](exercises_10.py) | 3 组基础练习、2 道进阶函数题（选做） |
| [test_demos_10.py](test_demos_10.py) / [test_exercises_10.py](test_exercises_10.py) | Demo 自检与练习验收 |
| [notes.md](notes.md) | 个人复盘 |

## 运行

从仓库根目录执行。环境准备和验证结果见[项目 README](../../README.md)。

```powershell
.\.venv\Scripts\python.exe lessons/10-tuples/01_tuple_ops_demo.py
.\.venv\Scripts\python.exe lessons/10-tuples/02_tuple_unpack_demo.py
.\.venv\Scripts\python.exe lessons/10-tuples/03_tuple_usage_demo.py
.\.venv\Scripts\python.exe -m pytest lessons/10-tuples -m basic -v
.\.venv\Scripts\python.exe -m pytest lessons/10-tuples -m advanced -v
.\.venv\Scripts\python.exe -m pytest lessons/10-tuples
```

## 要点（按原文顺序）

### 创建、访问与切片

元组是有序、不可变的序列。它允许重复值、混合类型和嵌套。长度、顺序及各位置引用的对象在创建后固定。已学写法见[第 2 章](../02-basic-data-types/03_list_tuple_demo.py)。例如 `(10, 'web', 10)` 混合了类型且有重复值。表达式没有歧义时，`point = 10, 20` 与 `point = (10, 20)` 等价。圆括号可以分组，`(50)` 得到整数。一个元素用 `(50,)` 或 `50,`，空元组用 `()` 或 `tuple()`。函数调用里要把元组整体传作一个参数，可写 `print((10, 20))`。

[第 3 章](../03-type-conversion/03_containers_demo.py)讲过构造器。它按迭代顺序取值，`tuple([1, 2, 3])` 得到 `(1, 2, 3)`，`tuple('Runoob')` 得到 `('R', 'u', 'n', 'o', 'o', 'b')`，`tuple(range(5))` 得到 `(0, 1, 2, 3, 4)`。

正向下标从 0 开始，末项可用 `-1`。例如 `('Google', 'Runoob', 1997, 2000)[0]` 得到 `'Google'`，`[-1]` 得到 `2000`，`(1, 2, 3, 4, 5, 6, 7)[1:5]` 得到 `(2, 3, 4, 5)`。单下标越界报 `IndexError`。切片返回元组并保留源元组，越界的整数边界会按范围调整。步长默认 1，负步长向前数，步长 0 报 `ValueError`。起止和步长均可省略，默认起止随方向变化。

设 `tup = ('Google', 'Runoob', 'Taobao', 'Wiki', 'Weibo', 'Weixin')`。

| Python 表达式 | 结果 | 含义 |
| --- | --- | --- |
| `tup[1]` | `'Runoob'` | 读取第二项 |
| `tup[-2]` | `'Weibo'` | 读取倒数第二项 |
| `tup[1:]` | `('Runoob', 'Taobao', 'Wiki', 'Weibo', 'Weixin')` | 从第二项取到末尾 |
| `tup[1:4]` | `('Runoob', 'Taobao', 'Wiki')` | 取下标 1 到 3，右边界排除 |
| `tup[:3]` | `('Google', 'Runoob', 'Taobao')` | 取前三项 |
| `tup[::2]` | `('Google', 'Taobao', 'Weibo')` | 从头开始，每隔一项取值 |
| `tup[::-1]` | `('Weixin', 'Weibo', 'Wiki', 'Taobao', 'Runoob', 'Google')` | 从末项向前取值 |

### 修改与删除

`(12, 34.56) + ('abc', 'xyz')` 得到 `(12, 34.56, 'abc', 'xyz')`，两个输入都保留。对元组项赋值会抛 `TypeError`，见[第 2 章第 7 节](../02-basic-data-types/03_list_tuple_demo.py)。需要编辑外层时，可以用 `list(sites)` 建列表，替换第一项、`append('Python')`，再用 `tuple(items)` 得到更新后的元组。列表转换是浅层的，内层对象仍可共享。经常增删、替换或原地排序时可以直接选列表。

`del tup[0]` 会抛 `TypeError`。模块顶层执行 `del tup` 则移除名称绑定，再读 `tup` 会抛 `NameError`。如果之前执行了 `alias = tup`，仍能通过 `alias` 访问原对象。

### 元组运算符

| Python 表达式 | 结果 | 含义 |
| --- | --- | --- |
| `len((1, 2, 3))` | `3` | 取元素个数 |
| `(1, 2, 3) + (4, 5, 6)` | `(1, 2, 3, 4, 5, 6)` | 拼接两个元组 |
| `('Hi!',) * 4` | `('Hi!', 'Hi!', 'Hi!', 'Hi!')` | 重复元素引用 |
| `3 in (1, 2, 3)` | `True` | 检查是否存在 |
| `4 not in (1, 2, 3)` | `True` | 检查是否缺少该项 |
| `(1, 2) == (1, 2)` | `True` | 比较长度和对应元素是否相等 |
| `(1, 2) < (1, 3)` | `True` | 按字典序比较第一个不同项。相同前缀下短者排前 |

元组 `a += b` 将名称 `a` 绑定到拼接结果，其他名称仍可访问原值。第 9 章的普通列表会在原对象上追加。元组的 `+` 和 `+=` 都要求另一边也是元组，`(1, 2) + [3, 4]` 会抛 `TypeError`，可写 `(1, 2) + tuple([3, 4])`。

### 遍历元组

`for site in ('Google', 'Runoob', 'Python'):` 依次读取三个站点名。需要编号时，`enumerate(sites)` 逐项给出 `(0, 'Google')`、`(1, 'Runoob')`、`(2, 'Python')`。循环目标 `for index, site in enumerate(sites):` 把每对值分配到两个变量。下一节解释这条规则。

【补充】要在页面上从 1 开始显示站点序号，可把循环头写成 `for number, site in enumerate(sites, start=1):`。第一轮得到 `1` 和 `"Google"`，站点在元组中的下标仍是 `0`。

### 元组打包与解包

把多个值组成元组叫打包，从可迭代对象依次取项并赋给多个目标叫解包。比如 `person = ('Runoob', 18, 'Python')` 后，`name, age, language = person` 分别得到这三个值。普通解包的目标和元素数量必须相等，否则报 `ValueError`。交换变量可写 `a, b = b, a`，先求右边的值，再完成左边赋值。原来是 `10, 20` 时，交换后是 `20, 10`。

对 `numbers = (1, 2, 3, 4, 5)`，`first, *rest = numbers` 得到 `1` 和 `[2, 3, 4, 5]`，`*rest, last = numbers` 得到 `[1, 2, 3, 4]` 和 `5`，`first, *middle, last = numbers` 得到 `1`、`[2, 3, 4]` 和 `5`。同一级只能有一个星号目标。星号结果总是列表，没有剩余项时为 `[]`，如 `first, *middle, last = (1, 2)`。固定目标所需元素不足时仍报 `ValueError`。

`name, _, language = person` 用普通变量 `_` 表示后续不用年龄，`first, *_, last = (10, 20, 30, 40, 50)` 可取两端，`_` 此时收到 `[20, 30, 40]`。嵌套解包要求每一级结构匹配，例如 `name, (age, language) = ('Runoob', (18, 'Python'))`。

Python 3.5 起支持在元组字面量中用星号按顺序展开可迭代对象。两个三元素元组可用 `(*left, *right)` 合并，也可在展开时插值，如 `(1, *(2, 3, 4), 5, 6)`。对元组、列表和区间混合展开，`(*(1, 2), *[3, 4], *range(5, 8))` 得到 `(1, 2, 3, 4, 5, 6, 7)`。原对象保留。

定义 `def total(*args):` 时，额外的位置实参会集中到元组 `args`，没有实参时为 `()`。`args` 是惯用名，可按用途改名，元组照常可索引、遍历。函数若返回 `sum(args)`，`total(1, 2, 3)`、`total(10, 20, 30, 40)` 和 `total()` 分别得到 `6`、`100` 和 `0`。调用处 `introduce(*person)` 等价于 `introduce('Runoob', 18, 'Python')`，也可以展开列表等可迭代对象。展开后缺少必需参数或传入过多参数时，调用会报 `TypeError`。

| 写法 | 操作 | 含义 |
| --- | --- | --- |
| `tup = 1, 2, 3` | 元组打包 | 将三个值组成一个元组 |
| `a, b, c = tup` | 基本解包 | 按顺序将三项交给三个目标 |
| `a, *b = tup` | 扩展解包 | 第一项给 `a`，剩余项构成列表 `b` |
| `(*tup1, *tup2)` | 字面量展开 | 逐项展开后组成元组 |
| `def func(*args)` | 函数参数打包 | 额外的位置实参收集成元组 |
| `func(*tup)` | 函数参数解包 | 各项分别成为位置实参 |

### 嵌套元组

`points = ((1, 2), (3, 4), (5, 6))` 可以表示多个坐标。`points[0]` 是 `(1, 2)`，`points[1][0]` 是 `3`，`points[2][1]` 是 `6`。对 `(('Tom', 90), ('Jack', 85), ('Lucy', 95))` 使用 `for name, score in students:`，每轮解包一条记录，可用 `f'{name}: {score}'` 输出姓名和分数。

### 元组内置函数

| 函数 | 含义 | 示例结果 |
| --- | --- | --- |
| `len()` | 计算元素个数 | `len((1, 2, 3))` → `3` |
| `max()` | 返回最大元素 | `max((5, 4, 8))` → `8` |
| `min()` | 返回最小元素 | `min((5, 4, 8))` → `4` |
| `sum()` | 按顺序累加数值 | `sum((1, 2, 3))` → `6` |
| `tuple()` | 从可迭代对象构造元组 | `tuple([1, 2, 3])` → `(1, 2, 3)` |
| `sorted()` | 按顺序重排，返回新列表 | `sorted((3, 1, 2))` → `[1, 2, 3]` |
| `any()` | 至少一项为真时返回 `True` | `any((0, 1, 0))` → `True` |
| `all()` | 每一项都为真时返回 `True` | `all((1, 2, 3))` → `True` |

极值要求参与比较的项能比较大小。`(2, 10, 8)` 的最大和最小值为 `10`、`2`，`('2', '10', '8')` 的最大和最小值为 `'8'`、`'10'`，后者逐字符比较。要把排序结果保存成元组可用 `tuple(sorted((3, 1, 2)))`。空输入时 `any(())` 得到 `False`，`all(())` 得到 `True`。

### 元组方法

| 方法 | 含义与示例 |
| --- | --- |
| `count(value)` | 返回匹配的项数。`(1, 2, 3, 2, 4, 2).count(2)` 得到 `3`，查 `5` 得到 `0`。 |
| `index(value[, start[, stop]])` | 返回给定范围内首个匹配在原元组中的下标，含 `start`、排除 `stop`。对 `('Google', 'Runoob', 'Python', 'Runoob')`，查 `'Runoob'` 得到 `1`，从下标 2 开始查得到 `3`。 |

元组没有 `append()`、`remove()`、`sort()` 这些原地编辑方法。`index()` 查不到会抛 `ValueError`。例如给定 `tup = (10, 20, 30)`，先用 `20 in tup` 确认存在，再用 `tup.index(20)` 得到 `1`。带范围查找时，全局存在仍可能在所选范围内缺失。

### 不可变性

外层元组的位置与引用固定。将一个名称重新赋值到不同的元组时，仍可用原别名观察旧值；此时 `original is current` 为 `False`。第 6 章的 [`id()` 与身份比较](../06-operators/functions.md)可用于观察对象标识。对象活着时标识稳定，CPython 用内存地址实现，其他实现可不同。

对 `record = (1, 2, [3, 4])` 执行 `record[2].append(5)` 后，得到 `(1, 2, [3, 4, 5])`。第三项仍引用原列表，给 `record[2]` 赋新值仍会抛 `TypeError`。这与[第 2 章内层对象示例](../02-basic-data-types/03_list_tuple_demo.py)的行为一致。

### 元组作为字典键

可哈希对象的哈希值在生命周期内保持稳定，相等的可哈希对象哈希值相同。元组每一项都可哈希时可作字典键，也可作集合元素，嵌套元组逐层应用该规则。例如 `locations = {(0, 0): 'Origin', (10, 20): 'Point A', (30, 40): 'Point B'}`，用新的坐标元组 `(10, 20)` 可以取到 `'Point A'`。若键中含列表，如 `(1, [2, 3])`，会抛 `TypeError`。[Python 3.11 可哈希对象](https://docs.python.org/3.11/glossary.html#term-hashable)

### 实际应用

对固定字段的位置约定清楚时，可用元组保存坐标 `(10, 20)`、RGB 颜色 `(255, 128, 0)`、日期字段 `(2026, 1, 1)` 或数据库记录，再按字段顺序解包。若函数体写 `return a + b, a - b, a * b`，以 `10`、`5` 调用时返回一个元组 `(15, 5, 50)`。可先存结果，也可直接写 `total, difference, product = calculate(10, 5)`。

### 元组与列表

| 特性 | 元组 | 列表 |
| --- | --- | --- |
| 定义语法 | `(1, 2, 3)` | `[1, 2, 3]` |
| 空对象 | `()` | `[]` |
| 单个元素 | `(1,)` | `[1]` |
| 是否有序 | 是 | 是 |
| 是否可变 | 外层不可变 | 可原地更新 |
| 允许重复元素 | 是 | 是 |
| 支持索引和切片 | 是 | 是 |
| 添加或删除元素 | 可构造更新后的元组 | 可原地增删 |
| 原地排序 | 用 `sorted()` 生成列表 | 支持 `sort()` |
| 作为字典的键 | 所有项均可哈希时可以 | 普通列表不可哈希 |
| 内存占用 | CPython 中同等规模通常较小 | CPython 中同等规模通常较大 |
| 适用场景 | 固定字段、成组返回、复合键 | 动态增删或替换 |

按数据用途选择类型。固定长度或不希望引用被替换时用元组。需要频繁调用 `append()`、`remove()`、`sort()` 等原地方法时用列表。内存占用受实现及具体对象影响。

### 常见错误

| 写法 | 原因 | 可用写法 |
| --- | --- | --- |
| `tup = (1)` | 圆括号只对整数表达式分组 | `tup = (1,)` |
| `tup[0] = 100` | 元组的元素引用固定 | 用切片拼接或编辑列表后构造结果 |
| `tup.append(4)` | 元组没有这个方法 | `tup = tup + (4,)` |
| `tup + [4, 5]` | 元组连接要求右侧为元组 | `tup + (4, 5)` |
| `tup.sort()` | 元组没有原地排序方法 | `tuple(sorted(tup))` |
| `tup.index(value)` | 查不到会抛 `ValueError` | 全范围查找可先用 `value in tup` |
| `a, b = (1, 2, 3)` | 普通解包要求项数匹配 | `a, b, c = (1, 2, 3)` |

### 小结

逗号决定非空元组的打包，索引、切片和遍历读取其内容，`count()` 和 `index()` 查询其元素。固定结构可以通过解包读出字段，复合键还要求每项可哈希。修改需求集中在外层增删或替换时，列表更方便。

## 【补充】和 JS/TS 的差异

| 场景 | Python | JS/TS |
| --- | --- | --- |
| 固定结构 | `(1, 2)` 是运行时元组，位置固定 | TS 的 `readonly [number, number]` 提供静态检查，运行时是数组 |
| 括号与逗号 | `(1, 2)` 得到二元组，`(1,)` 得到单元素元组 | JS 的 `(1, 2)` 是逗号表达式，结果为 `2` |
| 解包 | `a, b = (1,)` 报 `ValueError`，星号目标可在中间 | JS 的 `const [a, b] = [1]` 令 `b` 为 `undefined`，数组解构的 rest 只允许在末尾 |
| 位置实参 | `def f(*args)` 收集为元组，`f(*values)` 展开 | `function f(...args)` 收集为数组，`f(...values)` 展开 |
| 查找 | 元组 `index()` 缺值报 `ValueError` | JS 数组 `indexOf()` 缺值返回 `-1` |
| 复合键 | 元素相等且可哈希的元组可以用来查同一键 | JS 的 `Map` 用数组作键时比较引用，重新构造同值数组无法命中 |

## 【补充】原教程的适用条件

- `del tup` 的示例发生在模块顶层。函数内部读取已删除的局部名称会抛出 `UnboundLocalError`，它是 `NameError` 的子类。 [Python 3.11 执行模型](https://docs.python.org/3.11/reference/executionmodel.html#resolution-of-names)
- 普通解包的数量错误是 `ValueError`。右边不可迭代时会抛出 `TypeError`。同一级有多个星号目标属于语法错误。 [Python 3.11 赋值语句](https://docs.python.org/3.11/reference/simple_stmts.html#assignment-statements)
- `in` 可为全范围 `index()` 预先判断缺失。有 `start` 或 `stop` 时，应检查对应范围，或按需要处理 `ValueError`。 [Python 3.11 序列操作](https://docs.python.org/3.11/library/stdtypes.html#common-sequence-operations)
