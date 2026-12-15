"""第 8 章 · 转义字符。对照源码、字符内容和终端显示。

仓库根目录（已激活 .venv）：python lessons/08-strings/01_escape_demo.py
"""

# ── 1. 引号、换行与制表 ──────────────────────────────────────
# 格式：在单引号内用 \' 表示单引号，行尾的反斜杠则会忽略紧随的换行。
print("引号：", '\'Hello, world!\'')  # 'Hello, world!'

lines = "line1 \
line2 \
line3"
print("续行：", lines)  # line1 line2 line3

# 注意：\n 换行，\t 跳到下一制表位。基本转义见 ../01-basic-syntax/02_strings_demo.py 第 4 节。
print("换行：", "Hello, world!\nHow are you?")  # Hello, world! 下一行 How are you?
print("制表：", "Hello, world!\tHow are you?")  # 两句之间跳至下一制表位


# ── 2. 分清存储内容和光标动作 ───────────────────────────────
# 格式：repr(文本) -> str，把不可见字符显示为转义写法，便于观察。
# 注意：\b 退一格，\f 换页，\r 回到行首。用 repr 查看时不会移动光标。
# 原理：repr 用 \x 加两位十六进制数显示部分控制字符，\x08 是退格，\x0c 是换页。
# 注意：JS 调试字符串时也可以用 JSON.stringify 查看转义字符。它将退格写作 \b，repr 则显示 \x08。
backspace = "Hello,\b world!"
print("退格：", repr(backspace))  # 'Hello,\x08 world!'

print("换页：", repr("Hello,\f world!"))  # 'Hello,\x0c world!'

progress = "google runoob taobao\r123456"
print("回车：", repr(progress))  # 'google runoob taobao\r123456'

# 注意：\000 是一个码点为 0 的字符。
print("空字符长度：", len("\000"))  # 1


# ── 3. 进制转义和原始字符串 ─────────────────────────────────
# 格式：\ 加一至三位八进制数，或 \x 加两位十六进制数，写出对应码点的字符。
# 原理：八进制 101 和十六进制 41 都表示十进制 65，即 A 的码点。
# 注意：JS 的 "\x41" 也表示 A，"A".codePointAt(0) 得到 65。严格模式下不能写八进制转义 \101。
print("同一字符：", "\101", "\x41", ord("A"))  # A A 65

# 注意：r 前缀保留反斜杠，两个字符不会合成换行。
# 注意：JS 的 String.raw`\n` 也保留反斜杠和字母 n，长度为 2。
print("换行与原始文本的长度：", len("\n"), len(r"\n"))  # 1 2
