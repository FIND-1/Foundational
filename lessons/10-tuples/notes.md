# 第 10 章笔记

[记录与验收约定](../../README.md#笔记与验收约定)

学到哪节记哪节，以下各段按需选填，未学内容先留空。用自己的话说明并验证原因后，再勾选验收项。

## 1. 核心知识点

- **创建**：`10, 20` 与 `(10, 20)` 等价；单元素 `(50,)`，空元组 `()`；`(50)` 是整数。
- **解包**：`a, b, c = (1, 2, 3)` 数量必须相等，否则 `ValueError`。星号目标可放开头、中间、末尾，收集结果**永远是 `list`**，无剩余时为 `[]`，同级只能一个星号；切片保留原类型。
- **不可变是引用固定**：元组不能替换位置；`coords += (30,)` 新建后重新绑定（别名不受影响），列表 `+=` 是原地修改；内层列表可读可改。
- **字典键**：每一项都可哈希才能作键，含列表报 `TypeError`；等值的新元组能查到同一个键。
- **查询**：`count(value)` 只接受一个参数；`index(value, start, stop)` 含起点排除终点，找不到报 `ValueError`。`sorted()` 返回列表，要元组用 `tuple(sorted(...))`；`enumerate()` 每轮给 `(编号, 元素)`。
- **星号拓展**：`return a, b` 打包返回；`def f(*args)` 收集位置实参成元组；`f(*tup)` 展开；`(*left, *right)` 字面量合并。

## 2. 最小代码示例

```python
# 1. 星号目标是列表；切片保留原类型
numbers = (1, 2, 3, 4, 5)
first, *middle, last = numbers
print(middle, type(middle).__name__)              # [2, 3, 4] list
print(numbers[1:4], type(numbers[1:4]).__name__)  # (2, 3, 4) tuple

# 2. 元组 += 新建并重新绑定，别名不跟着变
coords = (10, 20)
alias = coords
coords += (30,)
print(coords, alias)                              # (10, 20, 30) (10, 20)

# 3. count 统计整体；index 才支持起点
tags = ("api", "ui", "docs", "ui", "ci")
print(tags.count("ui"), tags.index("ui", 2))      # 2 3
```

## 3. 与 JS/TS 的差异

- `(10, 20)` 在 Python 是二元组，在 JS 是逗号表达式得 `20`。
- 解包数量不符：Python 报 `ValueError`，JS 得到 `undefined`。
- 星号目标：Python 可放任意位置且结果固定是 `list`；JS `...rest` 只能放末尾。
- 元组 `==` 按值；JS 数组 `===` 按引用，`[1, 2] === [1, 2]` 为 `false`。
- `index()` 找不到报 `ValueError`；JS `indexOf()` 返回 `-1`。

## 4. 易错点与验证记录

- **星号目标不是元组**：原以为 `middle` 是 `(2, 3, 4)`，实测是 `list`。练习 1 用切片 `sites[1:3]` 失败也是同一原因（切片保留 `tuple`），改 `first_site, *middle_sites, last_site = sites` 后通过。
- **`search_start` 只属于 `index()`**：练习 3 写 `tags[search_start:].count(target)` 得到 1（期望 2），`count()` 不能指定起点；改为 `tags.count(target)`。
- **验证**：`pytest lessons/10-tuples` 10 passed；`first, *middle, last = (1, 2)` 得 `middle == []`。

## 5. 待解决的问题

- `**kwargs` 和参数组合留到第 11 章函数。
- 范围查找用 `in` 判断还是 `try/except ValueError`，下次练习比较。
- 元组与列表内存占用未实测。
