"""第 9 章列表 Demo 自检。"""

import importlib.util
from pathlib import Path

import pytest


@pytest.mark.parametrize(("filename", "outputs"), [
    ("01_list_ops_demo.py", (
        "站点切片： ['Runoob', 'Zhihu']",
        "删除第三项后： ['Google', 'Runoob', 2000]",
        "依次读取：1 2 3 ",
        "从另一个变量读取拼接后的列表： [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]",
        "重复内层列表后修改第一行： [[9], [9]]",
        "函数形式比较内容： False True",
    )),
    ("02_list_methods_demo.py", (
        "最大和最小的分数： 9 2",
        "整项追加： [1, [2, 3]]",
        "逐项追加和返回值： [1, 2, 3] None",
        "从下标 1 开始查找 ui： 2",
        "按位置取出 docs： docs ['ui', 'api', 'ui']",
        "按值删除第一个 ui： ['api', 'ui']",
        "排序副本和原列表： [1, 2, 10] [2, 1, 10]",
        "原地排序和返回值： [1, 2, 10] None",
        "按长度从大到小排序： ['docs', 'ui', 'qa']",
        "通过别名读取清空结果： []",
        "浅拷贝后的原列表： [[9], [2]]",
        "浅拷贝后的新列表： [[9], [2], [3]]",
        "独立创建每行： [[9], [0]]",
        "推导式筛选后平方： [9, 16]",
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
