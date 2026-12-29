"""第 8 章 · 字符串方法。观察查找、拆分、清洗和字符分类的边界。

仓库根目录（已激活 .venv）：python lessons/08-strings/03_methods_demo.py
"""

# ── 1. 在文件名中查找 ───────────────────────────────────────
# 格式：文本.endswith(后缀) -> bool，传元组表示匹配其中任意一个。
# 注意：JS 的 endsWith 一次检查一个后缀，这里可写 filename.endsWith(".py") || filename.endsWith(".js")。
filename = "app.test.py"
print("源文件：", filename.endswith((".py", ".js")))  # True

# 格式：文本.find(子串) 和 文本.rfind(子串) -> int，分别找最左、最右的起点。
# 注意：没有匹配时返回 -1，直接拿它做下标会读到末字符。
# 注意：JS 对应 filename.indexOf(".") 和 filename.lastIndexOf(".")，找不到也返回 -1。
first = filename.find(".")
last = filename.rfind(".")
print("两处点号：", first, last)  # 3 8
print("未命中：", filename.find("/"))  # -1

# 场景：只检查是否包含点号时，用 in 直接得到布尔值，类似 JS 的 name.includes(".")。
# 注意：首字符命中时下标 0 为假，未命中时 -1 反而为真，不能直接用 if name.find(".")。
hidden = ".env"
plain = "README"
hidden_index = hidden.find(".")
plain_index = plain.find(".")
print("查找点号下标：", hidden_index, plain_index)  # 0 -1
print("下标判断：", hidden_index != -1, plain_index != -1)  # True False
print("包含点号：", "." in hidden, "." in plain)  # True False

# 格式：文本.index(子串, 起点, 终点) -> int，返回原串下标，没找到会抛 ValueError。
# 原理：从第一个点号之后查到最后一个点号之前，左闭右开。
print("范围内的位置：", filename.index("test", first + 1, last))  # 4


# ── 2. 清洗并重组字段 ───────────────────────────────────────
# 格式：文本.lstrip(字符集合) -> str，只从左端连续去除集合中的字符。
# 注意：参数 "ab" 中的 a 和 b 都可被去掉，顺序不限。
print("去掉左端字符：", "bbaaXab".lstrip("ab"))  # Xab

# 格式：文本.split(分隔符, 最大切分次数) -> list[str]，即由字符串组成的列表。
# 注意：这里只切一次，第二个等号和它后面的内容都保留在最后一项。
# 注意：JS 的 record.split("=", 1) 限制返回项数，只得到 ["time"]。Python 限制切分次数。
record = "time=09:30=local"
fields = record.split("=", 1)
print("切一次：", fields)  # ['time', '09:30=local']

# 注意：显式分隔符保留空字段，无参按连续空白切。见 ../02-basic-data-types/functions.md 的 str.split()。
tags = "  web  api "
print("按空格：", tags.split(" "))  # ['', '', 'web', '', 'api', '']
print("按空白：", tags.split())  # ['web', 'api']

# 格式：分隔符.join(字符串序列) -> str，先切出单词，再在相邻单词之间加入连字符。
# 注意：JS 写 parts.join("-")，Python 把分隔符放在前面，并要求每一项都是字符串。
slug = "-".join(tags.split())
print("路径片段：", slug)  # web-api

# 格式：文本.splitlines(keepends=True) -> list[str]，保留行尾。默认去掉行尾。
# 注意：\r\n 算一个行边界，末尾换行不会多出一项。
# 注意：JS 的 rows.split(/\r?\n/) 会在末尾多出一个空字符串，splitlines() 不会。
rows = "web\r\napi\n"
print("按行：", rows.splitlines())  # ['web', 'api']
print("含行尾：", rows.splitlines(keepends=True))  # ['web\r\n', 'api\n']

# 格式：文本.strip() -> str，去掉两端空白。传字符串时从两端逐字符匹配。
# 注意：JS 的 trim() 对应这里的无参 strip()，给 trim 传 "ab" 也不能指定要去掉的字符。
print("保留内部空格：", tags.strip())  # web  api
print("两端字符集合：", "bbaaXab".strip("ab"))  # X

# 格式：文本.zfill(宽度) -> str，有符号时在符号后补零。
# 注意：JS 的 "-7".padStart(4, "0") 得到 "00-7"，它会把零放到负号前面。
print("符号位置：", "-7".zfill(4))  # -007


# ── 3. 拓展：字符映射 ───────────────────────────────────────
# 格式：str.maketrans(原字符, 目标字符, 删除字符) -> dict，按位置建立映射。
# 格式：文本.translate(映射表) -> str，把中文逗号换成英文逗号，删除感叹号。
table = str.maketrans("，", ",", "！")
print("替换和删除：", "前端，Python！".translate(table))  # 前端,Python


# ── 4. 拓展：三种数字判断 ────────────────────────────────────
# 格式：文本.isdecimal()、isdigit()、isnumeric() -> bool，依次检查十进制数字、数字、数值字符。
# 注意：三者都要求非空且每个字符都符合条件，上标数字和中文数词能区分它们。
# 注意：JS 正则 /^\d+$/ 只接受 ASCII 数字。全角 "２" 在 Python 中连 isdecimal() 都能通过。
digit = "²"
print("上标：", digit.isdecimal(), digit.isdigit(), digit.isnumeric())  # False True True

number = "四"
print("汉字：", number.isdecimal(), number.isdigit(), number.isnumeric())  # False False True
