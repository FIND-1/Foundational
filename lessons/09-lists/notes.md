# 第 9 章笔记

[记录与验收约定](../../README.md#笔记与验收约定)

学到哪节记哪节，以下标题按需选填。先用自己的话说出原因并验证结果，再勾选对应验收项。

## 1. 核心知识点

<!-- 用自己的话解释是什么、有什么用、适用条件 -->

- **三种删除方式选型**：`del items[i]` 按位置删且不要返回值；`pop(i)` 按位置删并返回该元素，默认 `-1`；`remove(值)` 按值删第一个匹配项，返回 `None`，找不到报 `ValueError`。按值删完再按下标操作时要重新确认下标，因为后面的项会前移。
- **`+=` 原地、`+` 新建**：`squares += more` 是在原列表末尾逐项追加，其他别名同步可见；`squares = squares + more` 生成新外层列表再绑定，别名看不到。`+` 右边必须是列表，`+=` 可接收任意可迭代对象。
- **嵌套与重复的引用**：`nested = [a, n]` 存的是内层列表的引用，改内层从哪边看都一样；`[[0]] * 2` 只创建一个内层列表，改一行会同步影响另一行。
- **按值比较与身份比较**：`==` 比长度和对应位置的值，`is` 比是否为同一对象；大小比较按字典序看第一个不同的对应元素，前缀较短者排前。`operator.eq(a, b)` 只是 `a == b` 的函数形式。
- **`max` / `min`**：返回极值元素本身，不排序；空可迭代对象默认报 `ValueError`，单个可迭代对象形式可用关键字 `default` 兜底。
- **查找与计数**：`count(值)` 统计相等项个数；`index(值[, 起点[, 终点]])` 返回首个匹配的原列表下标，找不到报 `ValueError`，起点包含、终点排除；只判断存在性时用 `值 in 列表`。
- **重排与复制**：`reverse()`、`sort()`、`clear()` 都是原地修改且返回 `None`；`sort` 默认按值升序、稳定排序，`key` 指定比较依据，`reverse=True` 降序；要保留原顺序时用 `sorted()` 或先 `copy()`。`copy()` 是浅拷贝：外层可独立增删，内层对象仍共享。
- **列表推导式（拓展）**：`[新值 for 变量 in 可迭代对象 if 条件]` 先遍历再筛选最后计算，创建新外层列表；等价于 `for` + `if` + `append`。

## 2. 最小代码示例

<!-- 一段可执行代码 + 预期输出，用来验证理解 -->

```python
# 1. remove 按值删，pop 按下标删并返回被删元素
labels = ["todo", "review", "todo", "release"]
labels.remove("todo")
removed = labels.pop(1)
print(removed, labels)                       # todo ['review', 'release']

# 2. += 原地追加，别名同步；+ 生成新列表
squares = [1, 4]
alias = squares
squares += [9]
print(alias, squares is alias)               # [1, 4, 9] True

# 3. 浅拷贝：外层独立，内层共享
rows = [[1], [2]]
copied = rows.copy()
copied.append([3])
copied[0][0] = 9
print(rows, copied)                          # [[9], [2]] [[9], [2], [3]]

# 4. == 比较内容和顺序；sort() 原地排序并返回 None
print([2, 3] == [2, 3], [1, 9] < [2, 0])     # True True
scores = [10, 1, 2]
result = scores.sort()
print(result, scores)                        # None [1, 2, 10]
```

## 3. 与 JS/TS 的差异

<!-- 只记录真正容易混淆、值得记住的区别 -->

- **负下标与越界**：Python `items[-1]` 直接读末项，越界报 `IndexError`；JS 要写 `items.at(-1)`，越界得到 `undefined`。
- **按位置删除**：Python `del items[i]` 会缩短列表；JS 用 `items.splice(i, 1)`，`delete items[i]` 只留空槽。
- **返回值习惯**：Python 的 `extend`、`remove`、`insert`、`reverse`、`sort`、`clear` 都返回 `None`，要靠打印列表本身看结果；JS 的 `push`/`splice`/`reverse`/`sort` 返回新长度或原数组。
- **查找失败**：Python `index()` 找不到报 `ValueError`；JS `indexOf()` 返回 `-1`。按值删除在 Python 有 `remove()`，JS 要 `indexOf` 确认非负再 `splice`。
- **数组比较**：Python `[2, 3] == [2, 3]` 为 `True`（按值）；JS `[2, 3] === [2, 3]` 为 `false`（按引用）。
- **默认排序**：Python `items.sort()` 数字默认按大小升序、字符串按字典序；JS 默认把元素转成字符串比较，数字必须写 `sort((a, b) => a - b)`。
- **浅拷贝写法**：Python `items.copy()` 或 `items[:]`；JS `items.slice()` 或 `[...items]`，两边都是外层新、内层共享。

## 4. 易错点与验证记录

<!-- 原先怎么理解、实际结果是什么、为什么出错 -->

- **漏掉「按值删除」这一步（`exercises_09.py` 第 2 题）**：原先直接执行 `removed_label = labels.pop(1)`，结果取到 `"review"`、剩下 `["todo", "todo", "release"]`，基础练习 2 项失败。错因是只做了按下标移除，没先按值删掉第一个 `"todo"`。`remove()` 按值删除第一个匹配项并返回 `None`，`pop()` 按下标删除并返回被删元素，两者要配合时**顺序不能颠倒**：先 `labels.remove("todo")` 得到 `["review", "todo", "release"]`，再 `labels.pop(1)` 才返回 `"todo"`、留下 `["review", "release"]`。
- **删除后下标会前移**：移除一项后，原本在前面的元素下标不变、后面的元素整体减 1，所以「删完再按下标取」容易取到别的元素。写练习时先用 `print` 打出每一步的返回值和列表当前内容，再确认下一步下标。
- **原地修改要看是否共享引用**：`labels.remove(...)` 和 `labels.pop(...)` 都改的是原列表，`labels_alias` 指向同一个对象，会一并看到变化；测试用 `current is getattr(work, alias_name)` 检查这一点，所以不能改成 `labels = ...` 重新绑定新列表。
- **练习复盘（`exercises_09.py`，基础 7 项 + 进阶 4 项全过）**：已修正第 2 题补上 `labels.remove("todo")`；另可清理：① 第 3 题 `sample_copy = samples.copy()` 行尾多余空格（PEP 8）；② 第 1 题 `queue.extend(list(extra))` 中的 `list()` 多余，`extend` 直接接收元组等可迭代对象，写 `queue.extend(extra)` 即可。

## 5. 待解决的问题

<!-- 暂时没理解的问题，下一次再验证 -->

- `sort(key=...)` 只跟过 Demo，后续学到函数（第 1 章 6 节已见 `def`，但自定义函数与 `key` 配合）时再独立写一遍，例如按长度排序、按元组某一项排序。
- `sorted()` 与 `sort()` 的选择再多对比几次，确认「需要原顺序保留」和「返回值是否为 `None`」这两个判断点。
- `copy()` 只复制外层，内层嵌套列表仍共享；内层也独立复制的写法留到后续章节或查阅标准库时再了解。
- 列表推导式目前只写单层单条件，多重循环和嵌套条件遇到时再回来补。
