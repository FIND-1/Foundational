# 第 7 章 · 数字函数与常量（Python 3.11）

`int()`、`float()`、`complex()` 的转换形式见[第 2 章速查](../02-basic-data-types/functions.md)和[第 3 章速查](../03-type-conversion/functions.md)。以下四张表接续 README 的数字字面量表，与原文章节顺序一致。

示例中的 `math` 和 `random` 分别通过 `import math` 和 `import random` 导入。`math` 模块的下列数值函数接受实数，`abs` 和 `pow` 也支持复数，`min` 和 `max` 可以比较其他可排序对象。除标有默认值、可变参数或列出单独调用形式外，签名中的参数都必填。普通 `math` 函数传入不支持的类型、漏传必填参数或违反位置限制会抛 `TypeError`。随机模块除 `random.random()` 外表中具名形参都支持按名称传入。常量直接读取。

## 数学函数

| Python 3.11 调用或名称 | 用途、参数和返回值 | 示例与结果 | 【补充】JS 对照与边界 |
| --- | --- | --- | --- |
| `abs(x, /)` | 【必会】数值 x 的绝对值。内置 int 和 float 保留各自类型，复数返回模长 float。 | `abs(-10) → 10` | Math.abs；不支持取绝对值的对象触发 TypeError。 |
| `math.ceil(x, /)` | 【必会】向上取整，内置实数返回 int。 | `math.ceil(4.1) → 5`<br>`math.ceil(-4.1) → -4` | Math.ceil；NaN 触发 ValueError，无穷触发 OverflowError。 |
| `cmp(x, y)`（历史） | 【了解】Python 3.11 已移除。对于具有全序关系的 x、y，用两次比较之差得到 -1、0、1。 | `(2 > 5) - (2 < 5) → -1` | JS 比较器可返回负数、零或正数。直接调用旧名触发 NameError。 |
| `math.exp(x, /)` | 【了解】返回 e 的 x 次方，结果为 float。 | `math.exp(1) → 2.718281828459045`<br>`math.exp(0) → 1.0` | Math.exp；结果过大触发 OverflowError。 |
| `math.fabs(x, /)` | 【了解】实数的绝对值，返回 float。 | `math.fabs(-10) → 10.0` | Math.abs；复数触发 TypeError。日常优先用 abs。 |
| `math.floor(x, /)` | 【必会】向下取整，内置实数返回 int。 | `math.floor(4.9) → 4`<br>`math.floor(-4.1) → -5` | Math.floor；NaN 触发 ValueError，无穷触发 OverflowError。 |
| `math.log(x, /)`<br>`math.log(x, base, /)` | 【了解】x 为正实数，可选底数 base 默认为自然底 e，返回 float。 | `math.log(math.e) → 1.0`<br>`math.log(100, 10) → 2.0`<br>`math.log(8, 2) → 3.0` | Math.log；非正参数触发 ValueError，底为 1 触发 ZeroDivisionError。 |
| `math.log10(x, /)` | 【了解】正实数 x 的常用对数，返回 float。 | `math.log10(100) → 2.0` | Math.log10；非正数触发 ValueError。 |
| `max(iterable, /, *, key=None)`<br>`max(iterable, /, *, default, key=None)`<br>`max(arg1, arg2, /, *args, key=None)` | 【必会】从可迭代对象或至少两个位置实参中返回最大的原元素，并列取首个。【了解】key 是单参数比较键函数，None 表示直接比较。default 仅用于可迭代形式为空时，无隐式默认元素。 | `max([2, 5]) → 5` | Math.max；空输入且未给 default 触发 ValueError，元素不可比或多实参形式传 default 触发 TypeError。 |
| `min(iterable, /, *, key=None)`<br>`min(iterable, /, *, default, key=None)`<br>`min(arg1, arg2, /, *args, key=None)` | 【必会】从可迭代对象或至少两个位置实参中返回最小的原元素，并列取首个。【了解】key 是单参数比较键函数，None 表示直接比较。default 仅用于可迭代形式为空时，无隐式默认元素。 | `min([2, 5]) → 2` | Math.min；空输入且未给 default 触发 ValueError，元素不可比或多实参形式传 default 触发 TypeError。 |
| `math.modf(x, /)` | 【了解】将实数拆为 (小数部分, 整数部分)，均为 float，符号与 x 相同。 | `math.modf(-3.5) → (-0.5, -3.0)` | JS 可用 Math.trunc 取整数部分，再做减法。 |
| `pow(base, exp, mod=None)` | 【必会】base 的 exp 次方，对应 **。两个参数必填。【了解】可选模数 mod 用于整型模幂。参数可按关键字传入。结果随操作数为 int、float 或 complex。 | `pow(2, 3) → 8`<br>`pow(2, 3, 5) → 3` | JS 用 **。零的负整数次幂触发 ZeroDivisionError。模为 0 触发 ValueError，非整数模幂触发 TypeError。负整数指数配模时要求底数与模互素。 |
| `math.pow(x, y, /)` | 【必会】【补充】原文表格未收录，只列了内置 `pow`。求实数 x 的 y 次方，**结果恒为 float**。两个参数都必填且只能按位置传入。 | `math.pow(2, 3) → 8.0`<br>`math.pow(2, 0.5) → 约 1.41421` | Math.pow 同样恒返回 number；按关键字传参或传三个参数触发 TypeError，底数为 0 且指数为负触发 ValueError（内置 `pow(0, -1)` 是 ZeroDivisionError），结果过大触发 OverflowError。日常优先用 `**` 或内置 `pow`。 |
| `round(number, ndigits=None)` | 【必会】number 必填，ndigits 为可选整数位数，可为负数。两参数均可用关键字。对内置 int/float，省略位数或传 None 得 int，指定整数位数返回输入的数值类型。恰好居中时取偶。 | `round(2.5) → 2`<br>`round(3.5) → 4` | Math.round 在中点朝正无穷舍入。非法位数触发 TypeError；省略位数时，NaN 触发 ValueError，无穷触发 OverflowError；二进制浮点近似会影响十进制舍入。 |
| `math.sqrt(x, /)` | 【必会】非负实数的非负平方根，返回 float。 | `math.sqrt(9) → 3.0` | Math.sqrt；负实数触发 ValueError。 |

【补充】复数平方根示例先执行 `import cmath`。 【了解】`cmath.sqrt(z, /)` 接收一个必填的位置参数 `z`（实数或复数），返回主平方根，类型为 `complex`。例如 `cmath.sqrt(-1)` 得到 `1j`。传入字符串会触发 `TypeError`。JS 的 `Math.sqrt(-1)` 返回 `NaN`，内置 `Math` 只处理实数平方根。

## 随机数函数

| Python 3.11 调用或名称 | 用途、参数和返回值 | 示例与结果 | 【补充】JS 对照与边界 |
| --- | --- | --- | --- |
| `random.choice(seq)` | 【必会】从非空可索引序列 seq 取一个原元素。 | `random.choice(range(10)) → 0～9 中的一个整数`<br>`random.choice(['雨']) → '雨'` | JS 通常生成随机索引。空序列触发 IndexError。 |
| `random.randrange(start, stop=None, step=1)` | 【必会】单位置参数作上界，起点为 0。双参数从 start 到 stop（不含），按非零整数 step 取样，返回 int。支持负步长。 | `random.randrange(2, 8, 2) → 2、4 或 6` | JS 需自行构造整数区间。空范围或步长为 0 触发 ValueError。推荐按位置传参，使用整数。 |
| `random.randint(a, b)` | 【必会】【补充】原文表格未收录。从闭区间 [a, b] 取一个整数，**两个端点都可能取到**，等价于 `randrange(a, b + 1)`。a、b 需为整数且 b ≥ a。 | `random.randint(1, 5) → 1、2、3、4 或 5` | JS 需 `Math.floor(Math.random() * (b - a + 1)) + a`；b < a 触发 ValueError（empty range），传入非整数触发 ValueError。 |
| `random.random()` | 【必会】无参数，返回 [0.0, 1.0) 内的 float。 | `0 <= random.random() < 1 → True` | Math.random；传参触发 TypeError。 |
| `random.seed(a=None, version=2)` | 【了解】设置生成器状态，返回 None。a 可取 None、int、float、str、bytes 或 bytearray；默认使用系统随机源（不可用时用时间）。version=2 使用字符串种子的全部位，1 兼容旧式字符串种子。 | `random.seed(7) → None` | Math.random 无标准设种接口。无效种子类型触发 TypeError。同环境同种子可重放相同调用序列。 |
| `random.shuffle(x)` | 【必会】原地打乱可变序列 x，返回 None。 | `items = [1, 2]`<br>`random.shuffle(items) → None` | JS 可实现原地洗牌。给多元素元组洗牌会触发 TypeError。 |
| `random.uniform(a, b)` | 【了解】在实数端点 a 和 b 之间均匀抽取一个浮点数，返回 float，端点可逆序。由于舍入，结果可能包含 b。 | `random.uniform(3, 3) → 3.0` | JS 可用 a + (b-a)*Math.random()。非数值输入可能触发 TypeError。 |

## 三角函数

| Python 3.11 调用或名称 | 用途、参数和返回值 | 示例与结果 | 【补充】JS 对照与边界 |
| --- | --- | --- | --- |
| `math.acos(x, /)` | 【了解】返回余弦值 x 的反余弦（弧度），类型为 float。输入范围 [-1, 1]，主值范围 [0, π]。 | `math.acos(1) → 0.0` | Math.acos；越界触发 ValueError。 |
| `math.asin(x, /)` | 【了解】返回正弦值 x 的反正弦（弧度），类型为 float。输入范围 [-1, 1]，主值范围 [-π/2, π/2]。 | `math.asin(0) → 0.0` | Math.asin；越界触发 ValueError。 |
| `math.atan(x, /)` | 【了解】返回正切值 x 的反正切（弧度），类型为 float。有限输入的主值范围为 (-π/2, π/2)。 | `math.atan(0) → 0.0` | Math.atan。 |
| `math.atan2(y, x, /)` | 【了解】先传纵坐标 y，再传横坐标 x。根据两者的符号确定象限，返回从正 x 轴转向点 (x, y) 的方向角（弧度），范围 [-π, π]，类型为 float。 | `math.atan2(1, 0) → 约 1.5708` | Math.atan2 同样先传 y。x 为零且 y 非零时方向竖直，无需求商。 |
| `math.cos(x, /)` | 【了解】求弧度 x 的余弦，返回 float。 | `math.cos(0) → 1.0` | Math.cos；无穷输入触发 ValueError。 |
| `math.hypot(*coordinates)` | 【了解】返回各坐标的欧氏范数，即点到原点的欧氏距离，类型为 float。可按位置传任意个实数坐标，零个时返回 0.0。二维时等于 √(x² + y²)。 | `math.hypot(3, 4) → 5.0` | Math.hypot。 |
| `math.sin(x, /)` | 【了解】求弧度 x 的正弦，返回 float。 | `math.sin(0) → 0.0` | Math.sin；无穷输入触发 ValueError。 |
| `math.tan(x, /)` | 【了解】求弧度 x 的正切，返回 float。 | `math.tan(0) → 0.0` | Math.tan；无穷输入触发 ValueError。 |
| `math.degrees(x, /)` | 【了解】将弧度 x 转成角度，返回 float。 | `math.degrees(math.pi / 2) → 90.0`<br>`math.degrees(math.pi) → 180.0` | JS 可用 x * 180 / Math.PI。 |
| `math.radians(x, /)` | 【了解】将角度 x 转成弧度，返回 float。基础题可查表使用。 | `math.radians(180) → 约 3.14159` | JS 可用 x * Math.PI / 180。 |

## 数学常量

| Python 3.11 调用或名称 | 用途、参数和返回值 | 示例与结果 | 【补充】JS 对照与边界 |
| --- | --- | --- | --- |
| `math.pi` | 【必会】圆周率 π 的浮点近似，类型为 float。 | `math.pi → 约 3.14159` | Math.PI |
| `math.e` | 【了解】自然对数的底的浮点近似，类型为 float。 | `math.e → 约 2.71828` | Math.E |

【补充】Python 3.11 文档：[数学模块](https://docs.python.org/3.11/library/math.html) · [随机模块](https://docs.python.org/3.11/library/random.html) · [内置函数](https://docs.python.org/3.11/library/functions.html)
