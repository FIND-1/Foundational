# 第 11 章 · Python3 字典

学习模式：Delta Learning（差异学习）

阅读材料：[菜鸟教程 · Python3 字典](../../source/11-dictionaries.html)

## 学习步骤

1. 先比较两种空字典的写法，再读到「字典键的特性」，运行 [Demo 01](01_dict_edit_demo.py)。先判断每次删除后，另一个变量还能看到什么。
2. 对照原文两张表读[函数速查](functions.md)，运行 [Demo 02](02_dict_methods_demo.py)。在每次调用前分别预测返回值和字典内容。
3. 独立完成[基础练习](exercises_11.py)，用测试核对。
4. 选做[进阶练习](exercises_11.py)，用函数合并配置、按复合键分组、统计各页面的事件次数。

## 知识点比对

| 分级 | 学习范围 |
| --- | --- |
| 已掌握 | [第 2 章第 4～6 节](../02-basic-data-types/04_set_dict_demo.py)的创建、按键读写、成员判断、`get` 和视图转列表 |
| 已接触待巩固 | [第 3 章](../03-type-conversion/03_containers_demo.py)的重复键、[第 9 章](../09-lists/README.md)的浅拷贝、[第 10 章](../10-tuples/03_tuple_usage_demo.py)的复合键 |
| 新增知识 | 删除条目与清空、等值数字键、共享初值、缺键写入、视图随字典变化、原地更新和按插入顺序弹出 |
| 拓展知识 | 【补充】用 `\|` 和 `\|=` 合并字典 |

## 学习验收标准

- [ ] 阅读完成
- [ ] 理解检查完成：预测两个 Demo 的输出，解释如何区分缺键和已有空值、为什么已有的 `None` 不会被默认值替换，更新旧键后 `popitem()` 会取走哪一项。
- [ ] 基础练习通过：能解释每次操作是否改变原字典，通过 `-m basic` 验证。
- [ ] 进阶练习通过（选做）：能解释边界输入的处理方式，并通过 `-m advanced` 验证。
- [ ] 本章完成

## 文件

| 文件 | 用途 |
| --- | --- |
| [01_dict_edit_demo.py](01_dict_edit_demo.py) | 删除、别名与等值键 |
| [02_dict_methods_demo.py](02_dict_methods_demo.py) | 初始值、视图、更新与取出 |
| [functions.md](functions.md) | 方法签名与异常 |
| [exercises_11.py](exercises_11.py) | 6 组基础练习、3 道进阶函数题（选做） |
| [test_demos_11.py](test_demos_11.py) / [test_exercises_11.py](test_exercises_11.py) | 示例与练习验收 |
| [notes.md](notes.md) | 个人复盘 |

## 运行

从仓库根目录执行，环境和测试说明见[项目 README](../../README.md)。

```powershell
.\.venv\Scripts\python.exe lessons/11-dictionaries/01_dict_edit_demo.py
.\.venv\Scripts\python.exe lessons/11-dictionaries/02_dict_methods_demo.py
.\.venv\Scripts\python.exe -m pytest lessons/11-dictionaries -m basic -v
.\.venv\Scripts\python.exe -m pytest lessons/11-dictionaries -m advanced -v
.\.venv\Scripts\python.exe -m pytest lessons/11-dictionaries
```

## 要点（按原文顺序）

### 创建字典

字典是从键到值的可变映射。用花括号包住键值对，冒号分隔键和值，逗号分隔各对。键唯一，值可以重复，也可以是任意对象。

沿用[第 2 章的字面量](../02-basic-data-types/04_set_dict_demo.py)，网站信息可以写成 `{'name': 'runoob', 'likes': 123, 'url': 'www.runoob.com'}`。可以只存一项 `{'abc': 456}`，也可以混用不同类型的键，如 `{'abc': 123, 98.6: 37}`。

【补充】原文的 `key=>value` 表示对应关系，实际写作 `key: value`。`dict` 是内置类型名，Python 允许用它作变量名，但这样会遮蔽构造器。可按用途取名为 `site` 或 `student`。

### 创建空字典

分别执行 `empty_dict = {}` 和 `empty_dict = dict()`，再运行下面三行，两次输出相同。

```python
print(empty_dict)                 # {}
print("Length:", len(empty_dict))  # Length: 0
print(type(empty_dict))           # <class 'dict'>
```

【补充】两种写法每次都会创建独立的字典。空集合用 `set()`，见[第 2 章](../02-basic-data-types/04_set_dict_demo.py)。

### 访问字典里的值

设 `student = {'Name': 'Runoob', 'Age': 7, 'Class': 'First'}`。`student['Name']` 得到 `'Runoob'`，`student['Age']` 得到 `7`。读取 `student['Alice']` 报 `KeyError: 'Alice'`。可选字段见[第 2 章的 get](../02-basic-data-types/functions.md)。

### 修改字典

`student['Age'] = 8` 将旧值改成 `8`，`student['School'] = '菜鸟教程'` 新增学校，按键读回 `'菜鸟教程'`。两种操作都直接修改原字典。

### 删除字典元素

| 顺次执行 | 操作范围 | 随后读取的结果 |
| --- | --- | --- |
| `del student['Name']` | 删除一项 | 再读该键报 `KeyError` |
| `student.clear()` | 清空全部条目 | `student` 仍指向空字典 |
| `del student` | 解除名称绑定 | 模块顶层再读 `student['Age']` 报 `NameError`，后续读取学校的语句不会执行 |

【补充】原文称 `del()` 为方法。`del` 是语句，删除名称后，其他变量仍可引用同一个对象，见 [Demo 01](01_dict_edit_demo.py)。

### 字典键的特性

1. 【补充】原文说键不能重复，指结果中同一键只占一个位置。字面量写重复键时，后值覆盖前值。先写 `'Name': 'Runoob'` 再写 `'Name': '小菜鸟'`，读取得到 `'小菜鸟'`。
2. 【补充】原文用“不可变”描述键。准确条件是可哈希，即哈希值在对象生存期内保持稳定，且相等对象的哈希值相同。字符串、数字和各项都可哈希的元组可以作键。`{['Name']: 'Runoob', 'Age': 7}` 创建时就报 `TypeError: unhashable type: 'list'`，含列表的元组也不行，见[第 10 章](../10-tuples/03_tuple_usage_demo.py)。

### 字典内置函数与方法

【补充】[Demo 02](02_dict_methods_demo.py) 中的 `prefs: dict[str, str | int | None]` 表示键为字符串，值可以是字符串、整数或 `None`。这让类型检查器知道字典后续会接收哪些值。类型里的 `|` 表示联合类型，两个字典对象之间的 `|` 才执行合并。

以下函数使用最初的 `student = {'Name': 'Runoob', 'Age': 7, 'Class': 'First'}`。

| 序号 | 函数 | 含义 | 示例结果 |
| --- | --- | --- | --- |
| 1 | `len(student)` | 返回键的总数 | `3` |
| 2 | `str(student)` | 返回可打印的字符串 | `"{'Name': 'Runoob', 'Age': 7, 'Class': 'First'}"` |
| 3 | `type(student)` | 返回类型对象 `dict` | `<class 'dict'>` |

【补充】原表的 `str` 示例把 `Class` 排在 `Age` 前。Python 3.11 按插入顺序显示，更新已有键不会改变它的位置。判断两个字典是否相等只比较键值对，忽略插入顺序。

以下各行独立从 `d = {'a': 1, 'b': 2}` 开始。第 5 项是成员运算。第 6、7、10 项返回动态视图，表中用 `list(...)` 展示当时的内容。

| 序号 | 方法或运算 | 含义与示例 |
| --- | --- | --- |
| 1 | `d.clear()` | 移除全部条目，得到空字典，调用返回 `None` |
| 2 | `d.copy()` | 浅拷贝，外层独立，内层对象共享 |
| 3 | `dict.fromkeys(seq[, val])` | 用可迭代对象提供键，共用初始值。`dict.fromkeys('ab')` 得到 `{'a': None, 'b': None}` |
| 4 | `d.get(key[, default])` | 按键取值，缺键时返回默认值，不写入。`d.get('c', 0)` 返回 `0` |
| 5 | `key in d` | 检查键是否存在，`'a' in d` 为 `True`，`1 in d` 为 `False` |
| 6 | `d.items()` | 键值对视图，`list(d.items())` 得到 `[('a', 1), ('b', 2)]` |
| 7 | `d.keys()` | 键视图，`list(d.keys())` 得到 `['a', 'b']` |
| 8 | `d.setdefault(key[, default])` | 已有则返回原值，缺键则写入并返回默认值。`d.setdefault('c', 0)` 新增 `'c'` 并返回 `0` |
| 9 | `d.update(dict2)` | 批量覆盖或新增，`d.update({'b': 3})` 将 `'b'` 改为 `3`，返回 `None` |
| 10 | `d.values()` | 值视图，`list(d.values())` 得到 `[1, 2]` |
| 11 | `d.pop(key[, default])` | 删除并返回对应值，`d.pop('a')` 返回 `1`。缺键且未给默认值时抛 `KeyError` |
| 12 | `d.popitem()` | 删除并返回最后插入的一对 `('b', 2)`，空字典抛 `KeyError` |

【补充】设 `prefs = {"theme": None}`。`prefs.get("lang", "zh")` 返回 `"zh"`，字典仍只有 theme。若要保存首次选择，用 `prefs.setdefault("lang", "zh")`。`prefs.setdefault("theme", "light")` 则保留已有的 `None`。更多场景见[如何选择缺键初始化方式](../../README.md#如何选择缺键初始化方式)。

【补充】更新旧键不移动位置，删掉再插入才排到末尾。遍历视图时增删键可能报 `RuntimeError` 或漏项。要边遍历边删除，可先用 `list(d)` 保存键。合并时，`d | other` 创建新字典，`d |= other` 原地更新，两者遇到同名键都取右值，不递归合并嵌套字典。

## 【补充】和 JS/TS 的差异

| 场景 | Python 3.11 | JS/TS |
| --- | --- | --- |
| 显式空值 | `{'x': None}.get('x', 1)` 保留 `None` | `({x: null}).x ?? 1` 得 `1` |
| 枚举 | 保存 `d.items()` 后仍能看到后续更新 | `Object.entries(obj)` 返回当时的数组 |
| 删除 | `pop` 返回旧值，`del` 缺键报错 | `Map.delete` 返回布尔值 |
| 合并 | `update` 返回 `None` | `Object.assign` 返回目标对象 |

[Python 3.11 字典与视图](https://docs.python.org/3.11/library/stdtypes.html#mapping-types-dict)
