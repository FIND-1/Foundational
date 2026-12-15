# 第 8 章 · 字符串函数速查

## 前章调用

- [第 1 章](../01-basic-syntax/functions.md)的 `print`（含 `end`、`flush`）、`len`、`str`、`count`、`startswith`。本章的长度和位置都以 Unicode 码点计。
- [第 2 章](../02-basic-data-types/functions.md)的 `ord`、`encode`、`decode`、`replace`、`split`、`join`。本章练习要用到 `split` 和 `join` 的组合。
- [第 3 章](../03-type-conversion/functions.md)的 `lower`、`repr`、`bin`、`oct`、`hex`。`repr("\r")` 返回带引号和可见反斜杠的文本，适合检查控制字符。
- [第 7 章](../07-numbers/functions.md)的 `max`、`min`。传单个字符串时按字符比较，空串且未提供 `default` 会抛 `ValueError`。

下表的 `s` 表示已经拿到的字符串实例，方法调用不改变它。正文按原表顺序收录了[全部 40 项](README.md#字符串内建函数与方法)，这里按使用场景查询。

## 进度条和格式化

| 调用 | 参数、用途与返回值 | 示例、异常与【补充】JS/TS 对照 |
| --- | --- | --- |
| 【了解】`range(stop, /)`、`range(start, stop, step=1, /)` | 返回可迭代的 `range` 对象，按步长生成整数。只传终点时起点为 0。起点包含，终点排除。位置参数须为整数或支持整数索引的对象。负步长可递减。 | `list(range(5, 0, -2))` → `[5, 3, 1]`。步长为 0 抛 `ValueError`，传小数或关键字抛 `TypeError`。JS 常用计数循环。 |
| 【了解】`time.sleep(secs, /)` | 先 `import time`。必填非负秒数，可用整数或浮点数，暂停当前线程后返回 `None`，实际等待可能更长。 | `time.sleep(0.05)` 暂停约 50 毫秒。负数抛 `ValueError`，字符串抛 `TypeError`。JS 的 `setTimeout` 用毫秒调度回调，调用后不会阻塞当前线程。 |
| 【了解】`s.format(*args, **kwargs)` | `s` 是模板。可传任意多个位置值和命名值，均可为零个。`{}` 顺序取值，`{0}` 指定位置，`{name}` 按名称取值，冒号后可写格式，`{{` 和 `}}` 输出花括号。返回 `str`。 | `"{name} {0:.1f}".format(2, name="耗时")` → `'耗时 2.0'`。缺位置抛 `IndexError`，缺名称抛 `KeyError`，括号不配对或混用自动和手动位置编号抛 `ValueError`。JS 常用模板字符串。 |

【必会】在当前作用域直接插值时用 f-string。`f"{7:04d}"` → `'0007'`，`f"{1.5:.2f}"` → `'1.50'`。格式要与值的类型匹配，`f"{1.5:d}"` 抛 `ValueError`。`%` 和 f-string 属于语法，详见[格式化表](README.md#字符串格式化)。

## 查位置、次数和边界

下表的 `sub` 是必填子串，`prefix` 和 `suffix` 是必填字符串或字符串元组，元组中任一项匹配即可。可选整数 `start`、`end` 默认是 0 和文本长度，支持负下标，也可用 `None` 表示对应默认边界。所有参数只按位置传入，错误类型或关键字调用会抛 `TypeError`。范围遵循左闭右开，返回的下标始终相对于原字符串。

| 调用 | 结果与示例 | 【补充】JS/TS 与选用建议 |
| --- | --- | --- |
| 【必会】`s.find(sub[, start[, end]], /)` | 首次命中的起点 `int`，失败为 `-1`。`"abcabc".find("b", 2)` → `4` | 类似 `indexOf`。下标 0 也算命中，判断位置用 `pos != -1`。 |
| 【必会】`s.rfind(sub[, start[, end]], /)` | 最后一次命中的起点 `int`，失败为 `-1`。`"abcabc".rfind("b", 0, 4)` → `1` | 类似 `lastIndexOf`，注意 Python 的第三个参数限定范围右端。 |
| 【了解】`s.index(sub[, start[, end]], /)` | 首次命中的下标 `int`，失败抛 `ValueError`。`"aba".index("a")` → `0` | JS 的 `indexOf` 未命中时返回 `-1`。 |
| 【了解】`s.rindex(sub[, start[, end]], /)` | 最后一次命中的下标 `int`，失败抛 `ValueError`。`"aba".rindex("a")` → `2` | 当缺失代表数据有误时可用，JS 需另行判断。 |
| 【了解】`s.count(sub[, start[, end]], /)` | 不重叠的匹配次数 `int`。`"aaa".count("aa")` → `1`，`"ab".count("")` → `3` | JS 无直接对应的字符串计数方法。 |
| 【必会】`s.startswith(prefix[, start[, end]], /)` | 返回 `bool`。`"src/app".startswith(("src/", "lib/"))` → `True` | `startsWith` 一次检查一个前缀。 |
| 【必会】`s.endswith(suffix[, start[, end]], /)` | 返回 `bool`。`"a.py?".endswith(".py", 0, 4)` → `True` | `endsWith` 可指定结束位置。仅判断文件后缀时优先用此方法。 |

## 清洗、拆分和连接

`chars` 是可选的字符串，默认 `None` 表示空白字符。提供字符串时，其中的每一个字符都是可去除的候选，空串表示无字符可去。三个方法都从指定端连续处理，遇到不匹配的字符就停。传入其他类型或使用关键字会抛 `TypeError`。

| 调用 | 结果与示例 | 【补充】JS/TS |
| --- | --- | --- |
| 【必会】`s.strip(chars=None, /)` | 处理两端，返回 `str`。`"--a-b-".strip("-")` → `'a-b'` | `trim()` 只去空白。 |
| 【了解】`s.lstrip(chars=None, /)` | 只处理左端，返回 `str`。`"baaxab".lstrip("ab")` → `'xab'` | `trimStart()` 只去左端空白。 |
| 【了解】`s.rstrip(chars=None, /)` | 只处理右端，返回 `str`。`" x\n".rstrip()` → `' x'` | `trimEnd()` 只去右端空白。 |

| 调用 | 参数、用途与返回值 | 示例、异常与【补充】JS/TS 对照 |
| --- | --- | --- |
| 【必会】`s.split(sep=None, maxsplit=-1)` | 返回 `list[str]`。两个参数可按位置或关键字传。分隔符默认合并连续空白、忽略首尾空白。传非空字符串按整段匹配，保留空字段。整数限制切分次数，负值不限。 | `"a::b".split(":", 1)` → `['a', ':b']`。`sep=""` 抛 `ValueError`，类型不合抛 `TypeError`。JS 的第二个参数限制返回项数。 |
| 【必会】`s.join(iterable, /)` | 必填可迭代对象，元素均须是字符串。以 s 作分隔符，返回 `str`，空序列得到 `''`。 | `".".join(["app", "py"])` → `'app.py'`。元素含数字抛 `TypeError`。JS 写 `parts.join(".")`。 |
| 【了解】`s.splitlines(keepends=False)` | 返回 `list[str]`。可按位置或关键字传布尔值，默认丢弃行边界，传 `True` 则保留。识别 `\n`、`\r`、`\r\n` 等，空串返回空列表。 | `"a\r\n".splitlines(True)` → `['a\r\n']`。传 `"yes"` 抛 `TypeError`。JS 按换行符切分时注意末尾空项。 |
| 【了解】`s.replace(old, new, count=-1, /)` | 必填旧子串和新子串，可选整数次数，负值表示全部，0 表示不换。返回 `str`。 | `"aaa".replace("a", "b", 2)` → `'bba'`。3.11 传 `count=2` 抛 `TypeError`。JS 全部替换可用 `replaceAll`。 |

【补充】`"  a  b ".split(None, 0)` 得到 `['a  b ']`，只跳过开头的空白。显式指定分隔符时 `"  a  b ".split(" ", 0)` 返回包含完整原串的列表。

## 大小写与字符判断

下面每个方法都只用字符串自身，没有额外参数，传参会抛 `TypeError`。大小写转换返回 `str`，判断返回 `bool`。所有下列判断对空串都返回 `False`。

| 调用 | 规则 | 示例与结果 |
| --- | --- | --- |
| 【了解】`s.capitalize()` | 第一个字符转为标题形式，其余转为小写 | `"pYTHON API".capitalize()` → `'Python api'` |
| 【必会】`s.lower()` | 转为小写 | `"API".lower()` → `'api'` |
| 【必会】`s.upper()` | 转为大写，长度可能变化 | `"ß".upper()` → `'SS'` |
| 【了解】`s.swapcase()` | 大写转小写，小写转大写 | `"Py3".swapcase()` → `'pY3'` |
| 【了解】`s.title()` | 把连续的大小写字符视作一段，段首标题化，其余小写 | `"it's".title()` → `"It'S"` |
| 【了解】`s.istitle()` | 含大小写字符，各段均符合标题大小写 | `"Web Api".istitle()` → `True` |
| 【了解】`s.islower()` | 至少有一个大小写字符，且这些字符均小写 | `"abc-1".islower()` → `True` |
| 【了解】`s.isupper()` | 至少有一个大小写字符，且这些字符均大写 | `"123".isupper()` → `False` |
| 【了解】`s.isspace()` | 全是空白字符 | `"\t\n".isspace()` → `True` |
| 【了解】`s.isalpha()` | 全是 Unicode 字母 | `"中文".isalpha()` → `True` |
| 【了解】`s.isalnum()` | 每个字符都是字母或数值字符 | `"a_1".isalnum()` → `False` |
| 【了解】`s.isdecimal()` | 全是十进制数字字符 | `"１２".isdecimal()` → `True` |
| 【了解】`s.isdigit()` | 也接受上标数字等数字字符 | `"²".isdigit()` → `True` |
| 【了解】`s.isnumeric()` | 还接受分数、中文数词等有数值属性的字符 | `"½".isnumeric()` → `True` |

【补充】JS 的 `toLowerCase()`、`toUpperCase()` 对应 `lower()`、`upper()`。其他分类在 JS 常借助正则。`[0-9]` 只覆盖 ASCII 数字。即使 `"²".isdigit()` 成立，`int("²")` 仍会抛 `ValueError`。反过来 `int("-2")` 能解析符号，`"-2".isdecimal()` 却是 `False`。

## 对齐、补零和制表位

`width` 是必填的整数最小宽度，按码点计，不足原长度时不截断。`fillchar` 是可选的单字符字符串，默认空格。类型错误、填充字符长度不为 1 或把仅限位置的参数写成关键字都触发 `TypeError`。以下都返回 `str`。

| 调用 | 规则与示例 | 【补充】JS/TS |
| --- | --- | --- |
| 【了解】`s.center(width, fillchar=' ', /)` | 居中。`"x".center(5, ".")` → `'..x..'` | 需分别处理两侧。 |
| 【了解】`s.ljust(width, fillchar=' ', /)` | 靠左，右侧补齐。`"x".ljust(3)` → `'x  '` | `padEnd` 可以用多字符填充串。 |
| 【了解】`s.rjust(width, fillchar=' ', /)` | 靠右，左侧补齐。`"-7".rjust(4, "0")` → `'00-7'` | 对应 `padStart`。 |
| 【了解】`s.zfill(width, /)` | 开头有 `+` 或 `-` 时在其后补零。`"-7".zfill(4)` → `'-007'` | `padStart(4, "0")` 不识别符号。 |
| 【了解】`s.expandtabs(tabsize=8)` | 可选整数制表位间隔，可按关键字传。换行或回车后重新计列，间隔 ≤ 0 会去掉制表符。`"ab\tc".expandtabs(tabsize=4)` → `'ab  c'` | 直接把每个制表符换为固定数量的空格会忽略当前列。 |

## 字符映射

【了解】`str.maketrans` 是静态方法，通过 `str` 调用，返回供 `translate` 使用的 `dict`。下面三种形式只接受位置参数。

| 签名 | 参数与规则 | 示例与结果 |
| --- | --- | --- |
| `str.maketrans(x, /)` | x 为字典，键用整数码点或单字符，单字符键转成码点。值用替换文本、码点或 `None` | `str.maketrans({"&": "and", 33: None})` → `{38: 'and', 33: None}` |
| `str.maketrans(x, y, /)` | 两个等长字符串，按位置建立替换关系 | `str.maketrans("甲乙", "AB")` → `{30002: 65, 20057: 66}` |
| `str.maketrans(x, y, z, /)` | 在上面的映射外，将字符串 z 中各字符标记为删除 | `str.maketrans("a", "A", "!")` → `{97: 65, 33: None}` |

x、y 长度不同，或字典键是长度不为 1 的字符串时，抛 `ValueError`。单参数传非字典、键为浮点数或第三个参数传 `None` 时，抛 `TypeError`。

【了解】`s.translate(table, /)` 接收一个可按整数码点查询的表，返回 `str`。查询缺项抛出 `LookupError` 时保留原字符，查到字符串就替换成该文本，查到整数就替换为对应字符，查到 `None` 就删除。非法返回类型抛 `TypeError`，码点超出 `0`～`0x10FFFF` 抛 `ValueError`。

```python
table = str.maketrans({"&": "and", "!": None})
print("A & B!".translate(table))  # A and B
```

【补充】JS 常用正则配合替换回调。Python 替换一段固定文本用 `replace` 即可，需要同时处理多种单字符时再建表。
