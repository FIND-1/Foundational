"""第 7 章数字练习验收。"""

import math
import random
import runpy

import pytest

import exercises_07 as work


@pytest.mark.basic
@pytest.mark.parametrize(("name", "expected"), [
    ("upper_degree", -4), ("lower_degree", -5), ("parts", (-0.75, -4.0)),
    ("rounded_first", 6), ("rounded_second", 8), ("angle_radians", math.pi),
])
def test_value(name, expected):
    actual = getattr(work, name)
    if actual is Ellipsis:
        pytest.skip(f"待完成：{name}")
    assert type(actual) is type(expected)
    assert actual == pytest.approx(expected)
    if name == "parts":
        assert all(type(part) is float for part in actual)


@pytest.mark.basic
def test_draw(monkeypatch):
    if work.draw is Ellipsis:
        pytest.skip("待完成：draw")
    candidates = range(work.start, work.stop, work.step)
    assert type(work.draw) is int
    assert work.draw in candidates

    # 用独立生成器重放同一批抽样，检查交出的结果能覆盖给定候选值。
    generator = random.Random(7)
    monkeypatch.setattr(random, "randrange", generator.randrange)
    observed = set()
    for _ in range(32):
        actual = runpy.run_path(work.__file__)["draw"]
        assert type(actual) is int and actual in candidates
        observed.add(actual)
    assert observed == set(candidates)


@pytest.mark.advanced
@pytest.mark.parametrize(("points", "expected"), [
    ((0, 0, 3, 4), 5.0), ((-1, -2, 2, 2), 5.0), ((2, 3, 2, 3), 0.0),
    ((2, 2, 3, 3), 2 ** 0.5),
])
def test_distance(points, expected):
    assert work.distance_between(*points) == pytest.approx(expected)
