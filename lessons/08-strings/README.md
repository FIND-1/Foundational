# 第 8 章 · Python3 字符串

学习模式：Delta Learning（差异学习）

阅读材料：[菜鸟教程本地原文](../../source/08-strings.html)

## 学习步骤

1. 读到「字符串更新」时，先预测 `var1[:6]` 是否包含空格。读转义表时，用 [Demo 01](01_escape_demo.py) 区分字符串里存的字符和终端显示的效果。
2. 对照 [Demo 02](02_format_demo.py) 看同一句话怎样用三种方式拼出，再给数字设置宽度和精度。回头读进度条时，就能解释 `{i:3}` 了。
3. 运行 [Demo 03](03_methods_demo.py)，观察同一段文本在不同参数下的结果。按需查[方法表](#字符串内建函数与方法)和[函数速查](functions.md)，不用背 40 项。
4. 独立完成[基础练习](exercises_08.py)，再选做一题请求头解析。环境、验收与测试说明见[项目 README](../../README.md)。

## 知识点比对

| 分级 | 学习范围 |
| --- | --- |
| 已掌握 | 引号、拼接、索引与切片见[第 1 章字符串 Demo 第 2～3 节](../01-basic-syntax/02_strings_demo.py)。重复、单字符与不可变性见[第 2 章第 2 个 Demo 第 1、3、8 节](../02-basic-data-types/02_str_bool_demo.py)。 |
| 已接触待巩固 | [第 1 章第 2、4 节](../01-basic-syntax/02_strings_demo.py)接触过 f-string 与原始字符串，[第 2 章速查](../02-basic-data-types/functions.md)介绍过 `split`、`join`、`replace`，[第 3 章字符 Demo 第 1～2 节](../03-type-conversion/04_chars_bytes_demo.py)区分码点和字节。本章看格式、分隔次数和空字段。 |
| 新增知识 | 控制字符、`%` 和 `str.format`、f-string 的格式说明与调试写法、查找失败的处理、按字符集合去除两端内容、按行切分。 |
| 拓展知识 | 终端进度条、旧格式化标志、Unicode 数字分类、字符映射与删除。读懂示例，使用时再查参数。 |

## 学习验收标准

- [ ] 未开始
- [ ] 阅读完成
- [ ] 示例理解完成：能预测并解释输出，尤其是 `find` 未命中、连续分隔符和带符号补零的结果。
- [ ] 基础练习通过：独立完成、通过 `-m basic` 验证，并能说明所用语法和选择理由。
- [ ] 进阶练习通过（可选）
- [ ] 本章完成

## 文件

| 文件 | 用途 |
| --- | --- |
| [01_escape_demo.py](01_escape_demo.py) | 观察控制字符、进制转义和原始字符串 |
| [02_format_demo.py](02_format_demo.py) | 对照三种格式化写法，读懂多行文本与数字格式 |
| [03_methods_demo.py](03_methods_demo.py) | 查找位置、清洗和重组字段、区分字符类别 |
| [functions.md](functions.md) | 按用途查签名、默认值、异常与 JS 对照 |
| [exercises_08.py](exercises_08.py) | 三组基础填空和一道可选函数题 |
| [test_demos_08.py](test_demos_08.py) / [test_exercises_08.py](test_exercises_08.py) | 示例自检与练习验收 |
| [notes.md](notes.md) | 个人复盘 |

## 运行

在仓库根目录执行。

```powershell
.\.venv\Scripts\python.exe lessons/08-strings/01_escape_demo.py
.\.venv\Scripts\python.exe lessons/08-strings/02_format_demo.py
.\.venv\Scripts\python.exe lessons/08-strings/03_methods_demo.py
.\.venv\Scripts\python.exe -m pytest lessons/08-strings -m basic -v
.\.venv\Scripts\python.exe -m pytest lessons/08-strings -m advanced -v
.\.venv\Scripts\python.exe -m pytest lessons/08-strings
```

## 要点（按原文顺序）

### 创建、访问与更新

单引号和双引号都能创建 `str`。给定 `var1 = 'Hello World!'` 和 `var2 = "Runoob"`，正向索引从 0 开始，`var1[0]` 取首字符 `'H'`。反向从 -1 开始，`var1[-1]` 取末字符 `'!'`。Python 没有单独的字符类型，结果仍是字符串。

`变量[头下标:尾下标]` 包含头、不包含尾。`var2[1:5]` 取下标 1、2、3、4，得到 `'unoo'`。`var1[:6]` 恰好包含下标 5 的空格，所以 `var1[:6] + 'Runoob!'` 得到 `'Hello Runoob!'`。原例只打印拼接结果，再读 `var1` 仍是 `'Hello World!'`；要让变量指向更新后的文本，需要把结果赋给它。

### 转义字符

普通字符串字面量里，反斜杠 `\` 和后面的字符可以共同表示一个字符。先分清源码和结果，例如 `"\n"` 长度为 1，而 `"\\n"` 长度为 2。下面的控制字符用常见终端的效果说明，实际字符可用 `repr` 查看。

| 写法 | 含义 | 示例与效果 |
| --- | --- | --- |
| 行尾 `\` | 忽略紧跟着的物理换行 | 在引号内分三行写 `line1`、`line2`、`line3`，前两行末尾加一个空格和反斜杠，得到 `line1 line2 line3`。空格来自源码。 |
| `\\` | 一个反斜杠 | `print("\\")` 输出 `\` |
| `\'` | 单引号 | `print('\'')` 输出 `'` |
| `\"` | 双引号 | `print("\"")` 输出 `"` |
| `\a` | 响铃请求 | `print("\a")` 可能响铃，也可能静音 |
| `\b` | 退格，光标向左移动一列 | `"Hello \b World!"` 在支持退格的终端显示 `Hello World!` |
| `\000` | 空字符 NUL，码点为 0 | `len("\000")` 为 1，打印时通常不可见 |
| `\n` | 换行 | `print("\n")` 写出一个换行，`print` 默认再追加一个 |
| `\v` | 垂直制表 | `"Hello \v World!"` 可能在下方继续显示 `World!` |
| `\t` | 水平制表 | `"Hello \t World!"` 中光标移到下一个制表位，再输出空格和 `World!` |
| `\r` | 回到当前行首 | `"Hello\rWorld!"` 可显示 `World!`，`"google runoob taobao\r123456"` 可显示 `123456 runoob taobao` |
| `\f` | 换页 | `"Hello \f World!"` 的显示取决于输出设备 |
| `\yyy` | 1～3 位八进制数，每位 0～7 | `"\012"` 是换行，`"\110\145\154\154\157\40\127\157\162\154\144\41"` 为 `Hello World!` |
| `\xyy` | `\x` 后恰好两位十六进制数 | `"\x0a"` 是换行，`"\x48\x65\x6c\x6c\x6f\x20\x57\x6f\x72\x6c\x64\x21"` 为 `Hello World!` |
| `\other` | 泛指未识别的转义 | 【补充】Python 3.11 会保留 `"\q"` 的反斜杠，并产生可能隐藏的 `DeprecationWarning`。要保留字面内容可写 `r"\q"`。 |

【补充】`\000` 和空串 `""` 长度不同。`\b` 和 `\r` 只控制光标，后续输出才会覆盖旧字符。比如 `"Hello,\b world!"` 的空格覆盖逗号，常见终端显示 `Hello world!`。日志文件中控制字符仍在。另见 [Demo 01](01_escape_demo.py) 的换行、制表、换页及 ASCII 示例。`ord('A')` 得到 65，`"\x41"` 就是 `'A'`。把整数 42 转成带前缀的文本，`bin`、`oct`、`hex` 依次得到 `'0b101010'`、`'0o52'`、`'0x2a'`，参见[第 3 章速查](../03-type-conversion/functions.md)。

**拓展应用：在同一行刷新进度。** 这里先用到后文的 [f-string](#f-string)。读代码时按下面三步看。

1. `for i in range(101):` 让 `i` 从 0 依次取到 100，每次执行缩进的代码。`i // 2` 把百分比换算成 0～50 个等号，剩余位置补空格。例如 `i` 为 5 时，`bar` 的方括号内有 2 个等号和 48 个空格。
2. `f"..."` 中的 `{bar}` 插入进度条文本。`{i:3}` 里冒号后是格式说明，数字 3 指最小宽度。整数默认靠右，左边补空格，所以 `f"{5:3}%"` 得到 `'  5%'`。花括号外的 `%` 会原样显示。
3. `\r` 让光标回到行首，`end=""` 取消行尾换行，`flush=True` 要求立即刷新。`time.sleep(0.05)` 每次暂停约 50 毫秒。循环结束后，未缩进的 `print()` 才换行。终端最后显示填满 50 格的进度条和 `100%`。

```python
# 说明：time.sleep() 让进度条在两次刷新之间短暂等待。
import time

for i in range(101):
    bar = "[" + "=" * (i // 2) + " " * (50 - i // 2) + "]"
    print(f"\r{bar} {i:3}%", end="", flush=True)
    time.sleep(0.05)
print()
```

### 字符串运算符

设 `a = "Hello"`，`b = "Python"`。成员判断也可以查找整个子串，见[第 6 章成员运算 Demo](../06-operators/04_member_id_demo.py)。

| 写法 | 含义 | 示例与结果 |
| --- | --- | --- |
| `+` | 连接 | `a + b` → `'HelloPython'` |
| `*` | 按整数次数重复 | `a * 2` → `'HelloHello'` |
| `[]` | 索引取一个字符 | `a[1]` → `'e'` |
| `[:]` | 左闭右开切片 | `a[1:4]` → `'ell'`，`a[0:2]` → `'He'` |
| `in` | 包含 | `'H' in a` → `True`，进入输出「H 在变量 a 中」的分支 |
| `not in` | 不包含 | `'M' not in a` → `True`，进入输出「M 不在变量 a 中」的分支 |
| `r` / `R` | 原始字符串前缀，保留反斜杠 | `print(r'\n')` 和 `print(R'\n')` 都打印字面量 `\n` |
| `%` | 左边模板中的 `%s` 给文本留位置，引号外的 `%` 把右边的值填进去 | `"Hello %s" % b` → `'Hello Python'` |

原例用两个独立的 `if` 判断成员关系。条件成立就执行对应的缩进块，条件不成立才执行配对的 `else`。代入上表的值，两个条件都成立。

```python
a = "Hello"
if "H" in a:
    print("H 在变量 a 中")  # H 在变量 a 中
else:
    print("H 不在变量 a 中")

if "M" not in a:
    print("M 不在变量 a 中")  # M 不在变量 a 中
else:
    print("M 在变量 a 中")
```

【补充】原始字符串仍要能识别结束引号，末尾不能有奇数个连续反斜杠。这里的 `r` 是字面量前缀。

### 字符串格式化

格式化就是按模板把值转换成文本。旧式写法借鉴 C 的 `sprintf`，单值可写 `"Hello %s" % "Runoob"`，多个位置按顺序提供元组。`"我叫 %s 今年 %d 岁!" % ("小明", 10)` 得到 `'我叫 小明 今年 10 岁!'`。这里左边是字符串，数字之间的 `%` 取余见[第 6 章](../06-operators/01_arith_compare_demo.py)。

| 格式符 | 含义 | 示例与结果 |
| --- | --- | --- |
| `%c` | 单个字符或 Unicode 码点，包含 ASCII | `"%c" % 65` → `'A'` |
| `%s` | 用 `str` 转为文本 | `"%s" % 42` → `'42'` |
| `%d` | 十进制整数 | `"%d" % 10` → `'10'` |
| `%u` | 【补充】兼容旧写法，效果同 `%d`，允许负值 | `"%u" % -2` → `'-2'` |
| `%o` | 八进制整数 | `"%o" % 10` → `'12'` |
| `%x` | 十六进制小写 | `"%x" % 26` → `'1a'` |
| `%X` | 十六进制大写 | `"%X" % 26` → `'1A'` |
| `%f` | 定点小数，默认 6 位小数 | `"%.2f" % 3.5` → `'3.50'` |
| `%e` | 科学计数法，用 e 表示 10 的幂 | `"%.1e" % 1200` → `'1.2e+03'` |
| `%E` | 科学计数法，用 E | `"%.1E" % 1200` → `'1.2E+03'` |
| `%g` | 按有效数字精度和指数选定点或科学计数法，通常去掉末尾多余的零 | `"%.3g" % 12345` → `'1.23e+04'` |
| `%G` | 同 `%g`，指数标记大写 | `"%.3G" % 12345` → `'1.23E+04'` |
| `%p` | 【补充】原表列为地址格式，Python 3.11 不支持 | `"%p" % 1` 抛出 `ValueError` |

【补充】`%o`、`%x`、`%X` 也保留负号，例如 `"%x" % -26` 得到 `'-1a'`。宽度表示最少占几列，不截断超宽内容。精度的含义随格式符变化。下面用引号标出空格。

| 辅助指令 | 作用 | 示例与结果 |
| --- | --- | --- |
| `*` | 从元组依次取宽度、精度，再取值 | `"%*.*f" % (6, 2, 3.5)` → `'  3.50'` |
| `-` | 左对齐 | `"%-4s" % "hi"` → `'hi  '` |
| `+` | 非负数也显示符号 | `"%+d" % 3` → `'+3'` |
| 空格 `<sp>` | 非负数前留一个空格 | `"% d" % 3` → `' 3'` |
| `#` | 给八、十六进制加前缀 | 【补充】`"%#o %#x %#X" % (10, 10, 10)` → `'0o12 0xa 0XA'`，八进制前缀为 `0o` |
| `0` | 数值前补零，符号在外 | `"%04d" % -7` → `'-007'` |
| `%` | `%%` 产生一个百分号 | `"%d%%" % 80` → `'80%'` |
| `(var)` | 按字典键取值 | `"%(name)s" % {"name": "雨"}` → `'雨'` |
| `m.n` | 最小总宽度 m，精度 n，对 `f` 指小数位数 | `"%6.2f" % 3.5` → `'  3.50'` |

Python 2.6 引入了 `str.format`。`"{} 今年 {age} 岁".format("小明", age=10)` 将第一个位置值填入 `{}`，再按名字填入 `{age}`。格式说明写在冒号后面，例如 `"{:.2f}".format(3.5)` 得到 `'3.50'`。

### 三引号

三单引号或三双引号能保留源码中的换行和缩进，方便书写 HTML、SQL 等多行文本，内层普通引号通常不用转义。普通三引号中 `\t`、`\n` 仍然生效，下面的 `]` 会另起一行，结束引号之前也有一次换行。

```python
para_str = """这是一个多行字符串的实例
多行字符串可以使用制表符
TAB ( \t )。
也可以使用换行符 [ \n ]。
"""
print(para_str)
```

在制表位间隔为 8 列的终端里，输出如下。最后一个空行来自字符串末尾的换行和 `print` 追加的换行。

```text
这是一个多行字符串的实例
多行字符串可以使用制表符
TAB (    )。
也可以使用换行符 [
 ]。

```

**用三单引号保留 HTML 布局。** `errHTML` 的首尾各有一次换行，按钮属性的双引号可以直接写。这里只给变量赋值，`%s` 仍是模板中的两个字符。要填入提示文字，可以再计算 `errHTML % "页面不存在"`。

```python
errHTML = '''
<HTML><HEAD><TITLE>
Friends CGI Demo</TITLE></HEAD>
<BODY><H3>ERROR</H3>
<B>%s</B><P>
<FORM><INPUT TYPE=button VALUE=Back
ONCLICK="window.history.back()"></FORM>
</BODY></HTML>
'''
```

**把多行 SQL 作为一个参数。** 原例假设已经有数据库游标 `cursor`，它的 `execute` 方法接收整段建表语句。下面只读代码，注意三单引号在圆括号内。没有准备游标时直接运行会触发 `NameError`。

```python
cursor.execute('''
CREATE TABLE users (
login VARCHAR(8),
uid INTEGER,
prid INTEGER)
''')
```

### f-string

从 Python 3.6 起，字符串前加 `f` 就可以直接写 `{表达式}`。Python 先求值，再按可选的格式说明把结果放回文本。设 `name = 'Runoob'`，`'Hello %s' % name` 与 `f'Hello {name}'` 同为 `'Hello Runoob'`。`f'{1+2}'` 得到字符串 `'3'`。变量就在手边时，优先用 f-string，省去对应占位符和参数的步骤。

- 字典 `w = {"name": "Runoob", "url": "www.runoob.com"}` 可直接按键读取。`f'{w["name"]}: {w["url"]}'` 得到 `'Runoob: www.runoob.com'`。Python 3.11 这里内外用不同引号。
- 从 3.8 起可以在表达式后加 `=` 方便调试。若 `x = 1`，`f'{x+1}'` 得到 `'2'`，`f'{x+1=}'` 得到 `'x+1=2'`。
- 【补充】`f"{7:03d}"` 得到 `'007'`，`0` 表示补零，`3` 是最小宽度，`d` 表示十进制整数。`f"{3.5:.2f}"` 得到 `'3.50'`。这两种写法只改变展示文本。

### Unicode 字符串

Python 3 的 `str` 统一表示 Unicode 文本，`u"雨"` 和 `"雨"` 相同。码点是字符在 Unicode 中的编号。`len("雨")` 是 1，而 UTF-8 编码后 `len("雨".encode())` 是 3。需要传输字节时才编码，收到字节后按对应编码解码。

【补充】原文用“8 位 ASCII、16 位 Unicode”解释 Python 2 的区别。ASCII 是 7 位字符集，Python 2 的 `str` 存字节，`u` 前缀表示 Unicode 文本。Unicode 没有统一的固定 16 位存储要求。

### 字符串内建函数与方法

以下按原表顺序列出。`s` 代表字符串，`b` 代表字节串。表中部分参数可以省略，涉及位置的 `start`、`end` 默认从头到尾，左闭右开。居中与左右对齐默认用空格填充，宽度不足时保留完整文本。调用细节见[速查](functions.md)。

| 序号 | 调用 | 含义与示例 |
| --- | --- | --- |
| 1 | `s.capitalize()` | 首字符转标题形式，其余转小写。`"pY".capitalize()` → `'Py'` |
| 2 | `s.center(width, fillchar)` | 居中，填充字符可省。`"a".center(3, "-")` → `'-a-'` |
| 3 | `s.count(sub, start, end)` | 统计范围内不重叠的出现次数。`"aaa".count("aa")` → `1` |
| 4 | `b.decode(encoding, errors)` | 将字节解码成文本，默认 UTF-8、严格报错。`b"A".decode()` → `'A'` |
| 5 | `s.encode(encoding, errors)` | 将文本编码成字节，默认 UTF-8、严格报错。`"A".encode()` → `b'A'` |
| 6 | `s.endswith(suffix, start, end)` | 判断指定范围是否以给定后缀结尾。`"a.py".endswith(".py")` → `True` |
| 7 | `s.expandtabs(tabsize=8)` | 用空格补至下一个制表位。`"ab\tc".expandtabs(4)` → `'ab  c'` |
| 8 | `s.find(sub, start, end)` | 首次匹配的起点，找不到返回 `-1`。`"abc".find("x")` → `-1` |
| 9 | `s.index(sub, start, end)` | 首次匹配的起点，`"abc".index("x")` 抛 `ValueError` |
| 10 | `s.isalnum()` | 非空且全是字母或数字。`"雨2".isalnum()` → `True` |
| 11 | `s.isalpha()` | 非空且全是 Unicode 字母，含汉字。`"雨".isalpha()` → `True` |
| 12 | `s.isdigit()` | 非空且全是数字，包括上标数字。`"²".isdigit()` → `True` |
| 13 | `s.islower()` | 至少有一个区分大小写的字符，且这些字符全小写。`"a2".islower()` → `True` |
| 14 | `s.isnumeric()` | 非空且全是有数值属性的字符。`"四".isnumeric()` → `True` |
| 15 | `s.isspace()` | 非空且全为空白。`" \t".isspace()` → `True` |
| 16 | `s.istitle()` | 有大小写字符，且各段符合标题大小写。`"Hi All".istitle()` → `True` |
| 17 | `s.isupper()` | 至少有一个区分大小写的字符，且这些字符全大写。`"A2".isupper()` → `True` |
| 18 | `s.join(iterable)` | 用 s 连接各字符串。`"-".join(["a", "b"])` → `'a-b'` |
| 19 | `len(s)` | 码点数。`len("雨A")` → `2` |
| 20 | `s.ljust(width, fillchar)` | 左对齐，右侧填充。`"a".ljust(3, ".")` → `'a..'` |
| 21 | `s.lower()` | 转小写。`"Py".lower()` → `'py'` |
| 22 | `s.lstrip(chars)` | 从左端去空白或指定字符。`"--x-".lstrip("-")` → `'x-'` |
| 23 | `str.maketrans(x, y[, z])` 或 `str.maketrans(字典)` | 按位置将 x 中的字符换成 y 中对应的字符，可选的 z 列出要删除的字符。表中整数是码点，`str.maketrans("a", "b")` → `{97: 98}` |
| 24 | `max(s)` | 按码点取最大字符。`max("aZ")` → `'a'` |
| 25 | `min(s)` | 按码点取最小字符。`min("aZ")` → `'Z'` |
| 26 | `s.replace(old, new, count)` | 从左替换，默认全部。`"aba".replace("a", "x", 1)` → `'xba'` |
| 27 | `s.rfind(sub, start, end)` | 最后一次匹配的起点，失败返回 `-1`。`"aba".rfind("a")` → `2` |
| 28 | `s.rindex(sub, start, end)` | 最后一次匹配的起点，失败抛 `ValueError`。`"aba".rindex("a")` → `2` |
| 29 | `s.rjust(width, fillchar)` | 右对齐，左侧填充。`"a".rjust(3, ".")` → `'..a'` |
| 30 | `s.rstrip(chars)` | 从右端去空白或指定字符。`"-x--".rstrip("-")` → `'-x'` |
| 31 | `s.split(sep=None, maxsplit=-1)` | 默认按连续空白切分。`"a:b:c".split(":", 1)` → `['a', 'b:c']` |
| 32 | `s.splitlines(keepends=False)` | 按行边界切分，传 `True` 保留行尾。`"a\r\nb\n".splitlines()` → `['a', 'b']` |
| 33 | `s.startswith(prefix, start, end)` | 判断指定范围是否以给定前缀开始。`"abc".startswith("b", 1)` → `True` |
| 34 | `s.strip(chars)` | 从两端连续去掉空白或集合内的字符。`"abbaXba".strip("ab")` → `'X'` |
| 35 | `s.swapcase()` | 大小写互换。`"Py".swapcase()` → `'pY'` |
| 36 | `s.title()` | 各段首字母标题化，后续字母小写。`"hI all".title()` → `'Hi All'` |
| 37 | `s.translate(table)` | 按第 23 项的表转换。映射到 `None` 表示删除，未列出的字符保留。`"ab".translate({97: None})` → `'b'` |
| 38 | `s.upper()` | 转大写。`"Py".upper()` → `'PY'` |
| 39 | `s.zfill(width)` | 左侧补零，保留开头的正负号。`"-7".zfill(4)` → `'-007'` |
| 40 | `s.isdecimal()` | 非空且全为 Unicode 十进制数字。`"２".isdecimal()` → `True`，`"²".isdecimal()` → `False` |

【补充】检查文件名是否含点时，`name.find(".") != -1` 可直接写成 `"." in name`。需要第一个点的位置时才用 `find`。不要写 `if name.find("."):`，因为 `".env"` 返回的下标 `0` 为假，而 `"README"` 返回的 `-1` 为真。只允许以 `".py"` 结尾时用 `name.endswith(".py")`。

### 【补充】和 JS/TS 的差异

| 场景 | Python 3.11 | JS/TS |
| --- | --- | --- |
| 模板插值 | `f"{price:.2f}"` | 模板字符串中可写 `${price.toFixed(2)}` |
| 长度 | `len("😀")` 为 1，按码点计 | `"😀".length` 为 2，按 UTF-16 码元计 |
| 查找位置 | `find` 找不到返回 `-1`，`index` 会抛异常。仅判断存在用 `in` | `indexOf` 找不到返回 `-1`，仅判断存在用 `includes` |
| 拆分限制 | `"a:b:c".split(":", 1)` 切一刀，保留后半段 | `"a:b:c".split(":", 1)` 最多返回一项 `["a"]` |
| 拼接 | `",".join(parts)` 要求元素全是字符串 | `parts.join(",")` 会转换元素 |
| 去首尾 | `strip("ab")` 逐字符匹配，遇到集合外的字符就停 | `trim()` 只处理空白 |

### 【补充】原教程勘误与不推荐写法

- **编码与制表位（4、5、7）**。Python 3 的 `bytes` 有 `decode`，`str` 有 `encode`。例如 ASCII 无法表示“雨”，`"A雨".encode("ascii")` 默认抛出 `UnicodeEncodeError`。第二个参数指定出错时的处理方式，传 `"ignore"` 跳过无法编码的字符，得到 `b'A'`，传 `"replace"` 用问号替换，得到 `b'A?'`。两者都会损失信息。`expandtabs(8)` 每隔 8 列设一个制表位，实际补几个空格取决于当前位置。
- **拼接与拆分（18、31）**。`join` 遇到整数会抛 `TypeError`。`split` 的默认分隔符是 `None`，显式传 `""` 会抛 `ValueError`。非负的 `maxsplit` 给出最多切几次，结果最多有 `maxsplit + 1` 项。
- **字符映射（23、37）**。原表的 256 字符表与 `deletechars` 参数不适用于 Python 3.11 的 `str.translate`。用 `str.maketrans` 的第三个参数列出要删除的字符，或直接把相应码点映射为 `None`。
