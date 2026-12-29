"""第 7 章 · 数字引用与整除。
用途：跟踪两个名字的绑定，比较两种除法的结果类型。
运行：./.venv/Scripts/python.exe lessons/07-numbers/01_number_demo.py
"""

# ── 1. 数字不可变，变量可以重新赋值 ──
# 格式：变量名 = 数值。这里先让两个名字都指向整数 7。
price = 7
saved_price = price
# 注意：加法算出新的数值，赋值让 price 指向这个结果。saved_price 仍指向原来的数。
# 注意：JS 用 let price = 7 和 const savedPrice = price 也能观察到这一点，price 加一后 savedPrice 仍为 7。
# 格式：整数的 price += 1 等价于 price = price + 1，见第 6 章 Demo 02。
price += 1
print('重新赋值后：', price, saved_price)  # 重新赋值后： 8 7

# 格式：del 名字。删除 price 后，仍可以读取 saved_price。
# 注意：批量删除见 ../02-basic-data-types/01_numbers_demo.py 第 6 节。
# 注意：JS 的 delete 常用于删除对象属性，不能用它删除 let 声明的局部变量。
del price
print('删除后的引用：', saved_price)  # 删除后的引用： 7


# ── 2. 整除结果的类型 ──
# 注意：负数的取整方向见 ../06-operators/01_arith_compare_demo.py 第 2 节。
# 格式：被除数 / 除数 -> 商。两个整数相除也返回浮点数。
print('普通除法：', saved_price / 2)  # 普通除法： 3.5

# 格式：被除数 // 除数 -> 向下取整的商。整数与浮点数混合整除得到浮点数。
# 注意：JS 的 2 和 2.0 都是 Number，Math.floor(7 / 2) 和 Math.floor(7 / 2.0) 得到的类型相同。
print('整除及结果类型：', saved_price // 2, saved_price // 2.0)  # 整除及结果类型： 3 3.0
print('浮点数整除：', 7.0 // 2)  # 浮点数整除： 3.0
