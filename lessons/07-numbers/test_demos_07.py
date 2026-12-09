"""按路径加载第 7 章 Demo，验证数值、可观察输出与随机抽样的约束。"""

import importlib.util
import math
from pathlib import Path
import random

import pytest


def load_demo(filename):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_numbers(capsys):
    module = load_demo("01_number_demo.py")
    assert not hasattr(module, "price")
    assert module.saved_price == 7
    assert capsys.readouterr().out.splitlines() == ["8 7", "7", "3.5", "3 3.0", "3.0"]


def test_math(capsys):
    load_demo("02_math_demo.py")
    lines = capsys.readouterr().out.splitlines()
    assert lines[:2] == ["10 5.0", "5 -3"]
    assert float(lines[2]) == pytest.approx(math.e)
    assert lines[3:] == [
        "10 10.0", "4 -4", "1.0 2.0", "2.0",
        "2 -3", "2 -3", "None None",
        "(-0.5, -3.0)", "(0.0, 3.0)", "8 0.125", "3",
        "2 4", "113.06", "2.67", "3.0 0.0", "负数没有实数平方根",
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
    assert capsys.readouterr().out.splitlines() == [
        module.card, str(module.draw), "True", "True", f"None {module.cards}", "True",
    ]


def test_trig(capsys):
    load_demo("04_trig_demo.py")
    lines = capsys.readouterr().out.splitlines()
    expected = [
        [math.pi / 2], [0, 0], [0, math.pi / 2], [1], [5],
        [1], [0], [90], [math.pi, math.e],
    ]
    for line, values in zip(lines, expected, strict=True):
        assert [float(value) for value in line.split()] == pytest.approx(values)
