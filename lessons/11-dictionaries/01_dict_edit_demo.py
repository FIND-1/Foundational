"""第 11 章 · 观察删除操作和等值键对字典的影响。

仓库根目录运行：.venv/Scripts/python.exe lessons/11-dictionaries/01_dict_edit_demo.py
"""

# ── 1. 删除条目、清空内容与删除名称 ──────────────────────────
student = {"Name": "Runoob", "Age": 7, "Class": "First"}
alias = student
# 格式：del 字典[键] 删除一项，缺键抛 KeyError。JS 的 Map.delete(key) 返回布尔值。
del student["Name"]
print("删除姓名后：", alias)  # {'Age': 7, 'Class': 'First'}

# 格式：字典.clear() -> None，原地移除全部条目，类似 JS 的 map.clear()。
result = student.clear()
print("清空后的别名和返回值：", alias, result)  # {} None

# 注意：del 名称只解除这个绑定，其他引用仍可用。JS 的 delete obj.key 删除属性。
del student
print("删除名称后：", alias)  # {}


# ── 2. 相等的数字键 ──────────────────────────────────────────
# 注意：True 与 1 相等且哈希值相同。JS 的 new Map([[1, "旧"], [true, "新"]]).size 为 2。
labels = {1: "旧", True: "新"}
print("键数和读取结果：", len(labels), labels[1])  # 1 新
