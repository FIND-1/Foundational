"""第 7 章数字练习验收。"""

import math

import pytest

import exercises_07 as work


@pytest.mark.basic
@pytest.mark.parametrize(("name", "expected"), [
    ("upper_degree", -4), ("lower_degree", -5),
    ("parts", (-0.75, -4.0)), ("angle_radians", math.pi),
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
def test_draw():
    if work.draw is Ellipsis:
        pytest.skip("待完成：draw")
    assert type(work.draw) is int
    assert work.draw in (3, 6, 9, 12)


@pytest.mark.advanced
@pytest.mark.parametrize(("points", "expected"), [
    ((0, 0, 3, 4), 5.0), ((-1, -2, 2, 2), 5.0), ((2, 3, 2, 3), 0.0),
    ((2, 2, 3, 3), 2 ** 0.5),
])
def test_distance(points, expected):
    assert work.distance_between(*points) == pytest.approx(expected)
