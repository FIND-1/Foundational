"""第 10 章元组 Demo 自检。"""

import importlib.util
from pathlib import Path

import pytest


@pytest.mark.parametrize(("filename", "outputs"), [
    ("01_tuple_ops_demo.py", (
        "省略圆括号： (10, 20)",
        "从整数区间创建元组： (0, 1, 2, 3, 4)",
        "原站点： ('Google', 'Runoob', 'Taobao')",
        "更新后的站点： ('Baidu', 'Runoob', 'Taobao', 'Python')",
        "删除名称后从别名读取： ('Google', 'Runoob', 'Taobao')",
        "元组连接后： (10, 20, 30) (10, 20)",
        "列表连接后： [10, 20, 30] [10, 20, 30]",
        "元组等值和大小比较： True True",
        "展示序号： 1 Google",
        "展示序号： 2 Runoob",
        "展示序号： 3 Taobao",
        "编号和站点： 0 Google",
        "编号和站点： 1 Runoob",
        "编号和站点： 2 Taobao",
    )),
    ("02_tuple_unpack_demo.py", (
        "解包记录： Runoob 18 Python",
        "收集中间： 1 [2, 3, 4] 5",
        "交换两端： 5 1",
        "收集末尾： 1 [2, 3, 4, 5]",
        "收集开头： [1, 2, 3, 4] 5",
        "没有剩余元素： 1 [] 2",
        "解包两级： Runoob 18 Python",
        "混合展开： (1, 2, 3, 4, 5, 6, 7)",
        "求和及空输入： 6 0",
        "展开元组传入求和： 15",
        "介绍： Runoob 18 Python",
        "成绩：Jack: 85",
    )),
    ("03_tuple_usage_demo.py", (
        "数字最大最小： 10 2",
        "字符串最大最小： 8 10",
        "排序所得列表： [2, 8, 10]",
        "把排序结果转回元组： (2, 8, 10)",
        "至少一项为真： True False",
        "每项都为真和空输入： True False True",
        "匹配次数和缺失次数： 2 0",
        "全部与指定范围的下标： 0 2",
        "指定范围内找不到： tuple.index(x): x not in tuple",
        "内层列表与原引用： (1, 2, [3, 4, 5]) True",
        "等值坐标查找： Point A",
        "复合键含有列表： unhashable type: 'list'",
        "和、差、积： 15 5 50",
    )),
])
def test_demo_output(filename, outputs, capsys):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(path.stem, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"无法加载 Demo：{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    lines = capsys.readouterr().out.splitlines()
    for line in outputs:
        assert line in lines
