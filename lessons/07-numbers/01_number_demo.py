"""第 7 章 · 数字引用与整除。
用途：跟踪两个名字的绑定，比较两种除法的结果类型。
运行：./.venv/Scripts/python.exe lessons/07-numbers/01_number_demo.py
"""

# ── 1. 数字不可变，变量可以重新赋值 ──
# 格式：变量名 = 数值。这里先让两个名字都指向整数 7。
price = 7
saved_price = price
# 注意：加法算出新的数值，赋值让 price 指向这个结果。saved_price 仍指向原来的数。
price = price + 1
print(price, saved_price)  # 8 7

# 格式：del 名字。删除 price 后，仍可以读取 saved_price。
# 注意：批量删除见 ../02-basic-data-types/01_numbers_demo.py 第 6 节。
del price
print(saved_price)  # 7


# ── 2. 整除结果的类型 ──
# 注意：负数的取整方向见 ../06-operators/01_arith_compare_demo.py 第 2 节。
# 格式：被除数 / 除数 -> 商。两个整数相除也返回浮点数。
print(saved_price / 2)  # 3.5
# 注意：// 向下取整。只要被除数或除数有一个是浮点数，结果就是浮点数。
print(saved_price // 2, saved_price // 2.0)  # 3 3.0
print(7.0 // 2)  # 3.0
