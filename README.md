# Foundational：Python 学习仓库

以 `source` 中的原始教程及其编号为唯一主线，按菜鸟教程顺序学习。`source` 与 `lessons/<NN-topic>/` 保持一一对应，不按实际学习天数拆建新 `day` 目录。课程中的【补充】是辅助理解，不是原教程新增章节。

为提高有 JS/TS 背景学习者的效率，仓库采用**差异化学习机制**（**Quick Review 速览学习** / **Delta Learning 差异学习** / **Core Learning 重点学习**），模式标明在各章 `README.md` 中、不写入目录名；并在 `lessons/reviews/` 独立规划跨章节阶段复习。完整路线规划与模式说明见 [课程索引](lessons/README.md) 与 [阶段复习机制](lessons/reviews/README.md)。

## 已导入原文的章节

可阅读 HTML 的互动脚本可能无法运行，外部链接与图片可能需要网络。在线原文链接见 [source 索引](source/INDEX.md)。

| 顺序 | 原始资料 | 学习目录 | 学习模式 | 完成条件 |
| --- | --- | --- | --- | --- |
| 1 | [基础语法](source/01-basic-syntax_files.html) | [基础语法教程](lessons/01-basic-syntax/README.md) | Core Learning | 能说明变量、缩进、切片和输出，并独立完成基础练习 |
| 2 | [基本数据类型](source/02-basic-data-types.html) | [基本数据类型教程](lessons/02-basic-data-types/README.md) | Core Learning | 能分辨主要类型与可变性，并完成本章练习 |
| 3 | [数据类型转换](source/03-type-conversion.html) | [数据类型转换教程](lessons/03-type-conversion/README.md) | Core Learning | 能区分隐式和显式转换，并完成本章练习 |
| 4 | [解释器](source/04-interpreter.html) | [解释器教程](lessons/04-interpreter/README.md) | Quick Review | 能进入并退出交互模式、运行脚本，并回答理解检查 |
| 5 | [注释](source/05-comments.html) | [注释教程](lessons/05-comments/README.md) | Quick Review | 能区分行注释、三引号字符串与文档字符串，并完成理解检查 |
| 6 | [运算符](source/06-operators.html) | [运算符教程](lessons/06-operators/README.md) | Core Learning | 能解释运算边界、短路与优先级，并独立完成基础练习 |
| 7 | [数字](source/07-numbers.html) | [数字教程](lessons/07-numbers/README.md) | Delta Learning | 能解释取整、随机区间和角度单位，完成增量练习 |
| 8 | [字符串](source/08-strings.html) | [字符串教程](lessons/08-strings/README.md) | Delta Learning | 能格式化输出、查找和清洗文本，解释分隔符对结果的影响 |
| 9 | [列表](source/09-lists.html) | [列表教程](lessons/09-lists/README.md) | Delta Learning | 能按值或位置编辑列表，判断原地操作与浅拷贝的影响 |
| 10 | [元组](source/10-tuples.html) | [元组教程](lessons/10-tuples/README.md) | Delta Learning | 能解包固定和剩余字段，解释连接赋值与复合键的边界 |
| 11 | [Python3 字典](source/11-dictionaries.html) | [字典教程](lessons/11-dictionaries/README.md) | Delta Learning | 能区分缺键和空值，预测视图、更新与删除的结果 |
| 12 | [Python3 集合](source/12-sets.html) | [集合教程](lessons/12-sets/README.md) | Delta Learning | 能按顺序需求去重，选择集合运算并判断原地修改的影响 |

在本地浏览器中打开上表的 HTML 文件，即可按章节标题阅读正文和代码示例。后续第 13～15 章将在导入对应 `source/` 原文后再逐章编写，详见 [课程索引](lessons/README.md)。

## 环境准备与通用流程

1. **创建并检查虚拟环境**（在仓库根目录打开 PowerShell；已有 Python 3.11 的 `.venv` 可跳过第一条）：

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

2. **按顺序学习**：读 `source/` 原文 → 读本章 `README.md` 与 `functions.md` → 运行本章 Demo（如有）→ 完成练习或理解检查 → 记录复盘。
3. **运行示例**：例如 `.\.venv\Scripts\python.exe .\lessons\01-basic-syntax\01_syntax_demo.py`（激活 `.venv` 后可用 `python` 代替前缀）。各章具体命令见对应章节 `README.md`。
4. **阶段复习与自由实验**：每完成 3～5 章进入 [阶段复习目录](lessons/reviews/README.md) 做跨章综合实践与错题复盘；自由实验放在 `lessons/playground/`；pytest 进阶用法见 [pytest 教程](lessons/tooling/pytest/README.md)。

## Pythonic 写法与取舍

**先看代码能否清楚表达意图，再考虑能否缩短。** 如果一行代码把校验、初始化和写入混在一起，拆成显式判断往往更容易维护。复盘练习时，可以从下面几个问题入手。下面的例子按需回看，遇到还没学过的写法可以先跳过。

- **需要判断、定位还是取值？** 只问是否存在时用 `in`。需要位置时再查下标。遍历时直接取元素，同时需要编号和元素时用 `enumerate`。见[第 8 章字符串](lessons/08-strings/README.md#字符串内建函数与方法)和[第 10 章元组](lessons/10-tuples/README.md)。
- **结果要保留什么？** 顺序、重复次数和返回类型都会影响写法。例如 `sorted(items)` 已经返回列表，无需再套 `list()`。如果还要保留重复次数，先转集合就会丢失信息。比较[第 7 章乘方结果的类型](lessons/07-numbers/README.md)和[第 12 章去重后的顺序](lessons/12-sets/README.md)。
- **谁能看到修改？** 分清返回新对象和原地修改。两个变量指向同一列表时，`items.sort()` 会让另一个变量也看到排序结果。需要保留原顺序时用 `sorted(items)`。
- **缺失和空值是否含义相同？** 要区分缺键和已有的 `None`，可显式判断 `key in data`。若 `0` 或 `False` 是有效值，用 `or` 兜底会误替换它们。见[第 6 章重试次数示例](lessons/06-operators/03_bitwise_logic_demo.py)。
- **一次遍历要做几件事？** 简单的筛选和转换适合推导式。若还要校验、记录错误或更新多个统计量，显式循环更容易逐步检查。对照[第 9 章列表推导式](lessons/09-lists/README.md)和[第 12 章用量统计](lessons/12-sets/03_agent_sets_demo.py)。
- **外部数据会不会覆盖固定字段？** 若接口允许新增动态键，把它们放进独立的子字典。这样即使状态名与总量字段同名，两者也能分别读写。

### 如何选择复制范围

先找出要修改的对象，再看哪些引用必须保持独立。可结合[第 9 章列表](lessons/09-lists/README.md)和[第 12 章会话配置](lessons/12-sets/README.md#1-会话能改哪些配置)对照。

| 修改需求 | 建议写法 | 需要注意 |
| --- | --- | --- |
| 只增删外层列表、字典或集合的成员 | `obj.copy()` 浅拷贝 | 嵌套对象仍然共享 |
| 大对象中只改一条已知路径 | 从外层到要修改的容器逐层复制 | 其他分支继续共享，新增写入路径时要重新检查 |
| 多个嵌套分支都要独立，结构可能变化 | 对普通数据用 `deepcopy(obj)` | 递归复制可能耗费较多时间和内存 |
| 对象包含连接或文件句柄 | 分离数据和运行时资源 | 单独决定资源由谁创建、复用和关闭 |

### 如何选择缺键初始化方式

[第 11 章字典](lessons/11-dictionaries/README.md)介绍了缺键处理。[第 12 章分组示例](lessons/12-sets/README.md#2-模型第一次出现时如何建组)可以用来观察以下写法何时创建默认值。

| 写法 | 键已存在时 | 适用场景 |
| --- | --- | --- |
| `if key not in groups` 后再赋值 | 跳过初始化分支 | 首次创建需要校验、记录日志或执行多个步骤 |
| `groups.setdefault(key, [])` | 调用前仍会创建空列表，随后返回已有值 | 普通字典偶尔补一组，默认值构造便宜 |
| `groups = defaultdict(list)` 后用 `groups[key]` | 直接返回已有值 | 反复按同一规则分组，允许下标读取缺键时写入 |

`deepcopy` 和 `defaultdict` 来自标准库，导入方式及调用限制见[第 12 章速查](lessons/12-sets/functions.md#补充agent-示例中的标准库)。学到相关章节后按需查阅。

## 练习通用做法与 pytest 结果说明

含分层练习的章节均采用统一结构，各章 `exercises_NN.py` 与 `README.md` 不再重复以下说明：

1. **基础练习（必做）**：将待填占位 `...` 改为自己的表达式或语句，优先复用题目给定的变量，不写死结果（只用当前章节基础语法，无需 `def`；若含脚本入口题，将 `raise NotImplementedError("练习待完成")` 替换为自己的代码）。
2. **进阶练习（可选）**：需先了解 `def` / `return` / `if` 等前置知识，将函数体内的 `raise NotImplementedError("练习待完成")` 替换为实现。
3. **验证命令**（不要修改配套的 `test_exercises_NN.py`）：
   - 只测基础练习：`.\.venv\Scripts\python.exe -m pytest <章节目录> -m basic -v`
   - 只测进阶练习：`.\.venv\Scripts\python.exe -m pytest <章节目录> -m advanced -v`
   - 全章验证（含 Demo 自检与全部练习）：`.\.venv\Scripts\python.exe -m pytest <章节目录> -v`

| 测试结果 | 含义与下一步 |
| --- | --- |
| `PASSED` | 该用例符合预期；继续检查同题的其他输入或边界。 |
| `FAILED` | 查看实际值与期望值的差异，回到自己的练习代码修改后重跑。 |
| `SKIPPED` | 该项仍保留待填占位（`...` 或模板 `NotImplementedError`）；基础项须完成，进阶项可选。 |
| `deselected` | 使用 `-m basic` / `-m advanced` 筛选时，本次未选中的其他层级用例。 |
| `ERROR` | 通常是语法或缩进错误阻止了测试导入练习文件，先按报错定位文件和行号修复。 |

## 章节静态类型检查

编写或调整课程时，在仓库根目录用 Pyright 检查整章。以下命令需要 Node.js 和 npm，首次运行可能需要下载指定版本。将末尾路径换成要检查的章节。

```powershell
npm exec --yes --package=pyright@1.1.414 -- pyright --pythonversion 3.11 --pythonpath .venv/Scripts/python.exe lessons/11-dictionaries
```

该版本默认使用 `standard` 模式。检查范围包括示例、练习和测试。`0 errors` 表示静态类型检查通过，实际输出和练习结果仍需运行 Demo 和 pytest 验证。

## 函数速查约定（`functions.md`）

各章 `functions.md` 均遵循以下约定，不再在每章顶部重复书写：

- **分级标签**：【必会】用于本章基础练习与高频日常操作；【了解】可在读到示例或拓展内容时再查。
- **签名核对**：以 Python 3.11 官方文档和目标解释器中的实际调用核实签名、默认值与传参限制。`inspect.signature()` 可辅助核对部分 API，例如 `len()`；`min()` 和 `max()` 的重载可查官方文档，并用实际调用验证。
- **符号含义**：`/` 之前的参数只能按位置传入；`*` 之后的参数只能按关键字传入；方括号 `[ ]` 表示可省略的可选参数；无默认值的参数为必填参数。

## 笔记与验收约定

- **学习笔记（`notes.md`）**：统一采用五段式结构（核心知识点 / 最小代码示例 / 与 JS/TS 的差异 / 易错点与验证记录 / 待解决的问题）。学到哪一小节就记哪一小节，按需选填、不摘抄教材、不提前填未学内容。
- **验收勾选**：请按实际掌握程度勾选各章 `README.md` 的验收清单，不能仅凭跑通 Demo 或测试通过就勾选「本章完成」，须能用自己的话解释写法、边界与差异。
