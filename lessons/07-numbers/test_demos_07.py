"""按路径加载第 7 章 Demo，验证数值、可观察输出与随机抽样的约束。"""

import importlib.util
import math
from pathlib import Path
import random

import pytest


def load_demo(filename):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(path.stem, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"无法加载 Demo：{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def output_values(capsys, labels):
    return labelled_values(capsys.readouterr().out.splitlines(), labels)


def labelled_values(lines, labels):
    assert len(lines) == len(labels)
    values = []
    for line, label in zip(lines, labels, strict=True):
        prefix = f"{label}： "
        assert line.startswith(prefix)
        values.append(line[len(prefix):])
    return values


def test_numbers(capsys):
    module = load_demo("01_number_demo.py")
    assert not hasattr(module, "price")
    assert module.saved_price == 7
    assert output_values(capsys, ["重新赋值后", "删除后的引用", "普通除法", "整除及结果类型", "浮点数整除"]) == ["8 7", "7", "3.5", "3 3.0", "3.0"]


def test_math(capsys):
    load_demo("02_math_demo.py")
    captured = capsys.readouterr().out.splitlines()
    assert captured.pop() == "复数平方根： 1j"
    assert captured.pop() == "负数没有实数平方根"
    lines = labelled_values(captured, [
        "abs", "math.ceil", "math.exp", "math.e 的幂", "abs 与 math.fabs", "math.floor",
        "math.log", "math.log10", "序列最值", "参数最值", "多个值参与比较", "空序列默认值",
        "math.modf 负数", "math.modf 整数", "pow", "浮点幂与整数幂", "pow 模幂", "round 整数",
        "round 小数", "round 浮点边界", "math.sqrt",
    ])
    assert lines[:2] == ["10 5.0", "5 -3"]
    assert float(lines[2]) == pytest.approx(math.e)
    assert float(lines[3]) == pytest.approx(math.e)
    assert lines[4:] == [
        "10 10.0", "4 -4", "1.0 2.0", "2.0",
        "2 -3", "2 -3", "2 -3", "None None",
        "(-0.5, -3.0)", "(0.0, 3.0)", "8 0.125", "8.0 8", "3",
        "2 4", "113.06", "2.67", "3.0 0.0",
    ]


def test_random(capsys):
    state = random.getstate()
    try:
        module = load_demo("03_random_demo.py")
    finally:
        random.setstate(state)
    assert module.card in ("A", "B", "C")
    assert module.draw in (2, 4, 6)
    assert 0.0 <= module.sample < 1.0
    assert module.replayed_pair == module.first_pair
    assert sorted(module.cards) == ["A", "B", "C"]
    assert module.result is None
    assert 1.5 <= module.delay <= 2.5
    assert output_values(capsys, ["抽取卡片", "随机整数", "单位区间", "重放随机结果", "洗牌结果与列表", "随机浮点范围"]) == [
        module.card, str(module.draw), "True", "True", f"None {module.cards}", "True",
    ]


def test_trig(capsys):
    load_demo("04_trig_demo.py")
    lines = output_values(capsys, [
        "角度转弧度", "弧度转角度", "单位圆最右点和最高点",
        "math.cos", "math.sin", "math.tan", "水平和竖直位移",
        "acos(0) 与 asin(1)", "acos(-1) 与 asin(-1)",
        "atan 同斜率（度）", "atan2 两个方向（度）", "水平和竖直方向（弧度）",
        "math.hypot", "两点距离", "四个分量", "math.pi 与 math.e",
    ])
    assert lines.pop(2) == "(1, 0) (0, 1)"
    expected = [
        [math.pi / 2], [90],
        [1], [1], [0], [8.66, 5.0],
        [math.pi / 2, math.pi / 2], [math.pi, -math.pi / 2],
        [53.13, 53.13], [53.13, -126.87], [0, math.pi / 2],
        [5], [5], [6.5574], [math.pi, math.e],
    ]
    for line, values in zip(lines, expected, strict=True):
        assert [float(value) for value in line.split()] == pytest.approx(values)
