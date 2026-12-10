# 第 7 章笔记

## 1. 核心知识点

- **`abs` 的返回类型**。容易漏掉的是 `bool` 进、`int` 出。`Decimal` 和 `Fraction` 保留自身类型，下面的 `Decimal("-1.50")` 取绝对值后仍保留尾零。
- **复数与坐标**。`abs(3 + 4j)` 和 `math.hypot(3, 4)` 算的是同一段距离，实部和虚部就是点的横纵坐标。
- **三角函数的实际定位**。普通 Web 业务里用得少，做图形、地图和可视化时按需查。回看[单位圆图](README.md#从角度到单位圆)、[主值范围](functions.md#三角函数)和 [Demo 第 4 节的象限对照](04_trig_demo.py)。

## 2. 最小代码示例

```python
import math
from decimal import Decimal

print(abs(True), abs(Decimal("-1.50")))  # 1 1.50
print(abs(3 + 4j), math.hypot(3, 4))  # 5.0 5.0
print(math.degrees(math.atan2(1, 0)), math.degrees(math.atan2(-1, 0)))  # 90.0 -90.0

# 北京 → 上海的初始方位角和球面距离
lat1, lon1, lat2, lon2 = 39.9042, 116.4074, 31.2304, 121.4737
phi1, phi2 = math.radians(lat1), math.radians(lat2)
dlambda = math.radians(lon2 - lon1)
y = math.sin(dlambda) * math.cos(phi2)
x = math.cos(phi1) * math.sin(phi2) - math.sin(phi1) * math.cos(phi2) * math.cos(dlambda)
print(round(math.degrees(math.atan2(y, x)) % 360, 2))  # 153.07（东南方向）

dphi = math.radians(lat2 - lat1)
a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
print(round(2 * 6371.0088 * math.asin(math.sqrt(a)), 2))  # 1067.31（km，Haversine）
```

## 3. 与 JS/TS 的差异

- JS 的 `Math.abs` 返回 `number`。JS 没有内置复数类型，求模长可以把实部、虚部分别传给 `Math.hypot`。
- `atan2(y, x)` 两边都是纵坐标在前。Python 有 `math.degrees(x)`，JS 里用 `x * 180 / Math.PI` 把弧度转成度。
- `Math.acos(2)` 返回 `NaN`，`math.acos(2)` 抛出 `ValueError`。Python 里可以先判范围或用 `try/except ValueError`。

## 4. 易错点与验证记录

- **位置参数**。`abs(x=-1)` 会抛出 `TypeError: abs() takes no keyword arguments`。
- **度与弧度**。`math.sin(90)` 得到约 `0.894`，传入 `math.radians(90)` 才得到 `1.0`。
- **坐标顺序**。对点 `(3, 4)`，把 `atan2(4, 3)` 写成 `atan2(3, 4)`，换算后的角度就从 53.13° 变成了 36.87°。`atan2(0, 0)` 返回 `0.0`，但原点没有方向，业务里要单独处理。
- **复数的方向角**。用 1000 个随机复数、带符号的零、`nan` 和 `inf` 对照过 `cmath.phase(z)` 与 `math.atan2(z.imag, z.real)`。两者对 `complex(-0.0, -0.0)` 都给出 `-π`，对 `complex(0.0, -0.0)` 都给出 `-0.0`。
- **接近竖直时的浮点误差**。`math.cos(math.pi / 2)` 约为 `6.12e-17`，`tan` 得到约 `1.63e16`。取 π/2 两侧相邻的浮点数，`tan` 从 `3.53e15` 跳到 `-6.22e15`，连符号都变了。
- **判竖直用容差**。这次用 `abs(math.cos(angle)) < 1e-9`，在 90° 附近相当于允许约 `5.7e-8°` 的偏差。试过 `1e-12`，相差 `1e-12` 弧度时已判不进。89.99° 的余弦约为 `1.7e-4`，能与竖直区分开。

**京沪实测**

- **方位角**。经纬度先转弧度，最后用 `math.degrees(...) % 360` 归到 `[0, 360)`。北京到上海约 153.07°，漏转弧度得到 259.85°。用正北、正东、正南、正西校验，依次得到 0°、90°、180°、270°。
- **球面距离**。Haversine 和球面余弦定理都得到 1067.31 km。经度同差 1°，赤道上约 111.2 km，北纬 60° 约 55.6 km，经度差不能直接当距离用。
- **短距离精度**。赤道上经度只差 `1e-8` 度时，Haversine 仍得 `1.112e-06 km`，球面余弦公式中 `acos` 的参数已舍入到 1，结果为 `0.0`。差 `1e-10` 度时也观察到归零。

## 5. 待解决的问题

- **`pyproj` 椭球对照还没做**：`.venv` 未安装 `pyproj`（`requirements-dev.txt` 只有开发工具），所以上面只有球面近似结果，没有 WGS84 椭球的 `Geod.inv()` 对照；需要时再装并比对 `fwd_azimuth` 与 `s12`，缺口大小需实测，不凭印象下结论。
- **批量点位**：上千条轨迹时用 NumPy 向量化算方位角和距离的写法，留到真正用 NumPy 时再练。
- **`shapely` / `pyproj` 在项目里的选型**：什么场景该用球面公式、什么场景必须上椭球，等有真实需求时再查文档确认。
