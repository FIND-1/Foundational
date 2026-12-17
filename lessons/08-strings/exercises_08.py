"""第 8 章练习（分「基础练习」与「进阶练习」两层）。"""

# ── 基础练习 1. 格式化构建记录 ──────────────────────────────
# 用 f-string 生成一行「构建 #编号 耗时 秒数s」。
# 编号按十进制至少占 4 位，不足左侧补零。秒数固定显示两位小数。
build_id = 23
duration = 1.5
build_message = f"构建 #{build_id:04d} 耗时 {duration:.2f}s"


# ── 基础练习 2. 查找资源名中的位置 ──────────────────────────
# 用字符串方法分别取得最后一个点号、首个问号的下标。没找到时保留 -1。
asset = "logo.dark.svg"
extension_dot = asset.rfind(".")
query_start = asset.find("?")


# ── 基础练习 3. 处理文本字段 ────────────────────────────────
# 3.1 从两端去掉连续的 # 和 -，保留中间的所有字符。
raw_tag = "-##web-api#-#"
tag = raw_tag.strip("#-")

# 3.2 只按第一个冒号切分，保留剩余内容，结果为两项组成的列表。
line = "origin:https://example.com:8080"
pair = line.split(":", 1)

# 3.3 按空白分词，再用一个斜杠连接，相邻空白不产生空字段。
route = "  docs\t python   strings  "
path =  "/".join(route.split())


# ── 进阶练习（可选）─────────────────────────────────────────
# 前置：def 定义函数，return 返回结果，if 处理分支，元组保存两个字段。
def parse_header(text):
    """解析一行请求头文本，返回 (字段名, 值)。

    第一个英文冒号分隔两部分。字段名去两端空白并转小写。
    值只去两端空白，允许为空，保留内部空格、冒号和大小写。
    缺少冒号或清理后字段名为空时返回 None。输入保证为 str。
    """
    # 1. 按第一个冒号切分，得到两部分。
    parts = text.split(":", 1)
    if len(parts) != 2:
        return None

    # 2. 清理字段名和字段值。
    name, value = parts[0].strip().lower(), parts[1].strip()

    # 3. 字段名为空时返回 None。
    if not name:
        return None

    # 4. 返回元组 (字段名, 值)。
    return (name, value)