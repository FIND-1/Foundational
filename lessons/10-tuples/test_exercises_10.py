"""第 10 章元组练习验收。"""

import pytest

import exercises_10 as work


@pytest.mark.basic
@pytest.mark.parametrize(("name", "expected"), [
    ("first_site", "home"),
    ("middle_sites", ["search", "profile"]),
    ("last_site", "settings"),
    ("route", ("home", "cart", "checkout")),
    ("match_count", 2),
    ("match_index", 3),
])
def test_field(name, expected):
    actual = getattr(work, name)
    if actual is Ellipsis:
        pytest.skip(f"待完成：{name}")
    assert type(actual) is type(expected)
    assert actual == expected


@pytest.mark.basic
def test_original_route_preserved():
    if work.route is Ellipsis:
        pytest.skip("待完成：route")
    assert type(work.original_route) is tuple
    assert work.original_route == ("home", "cart")
    assert work.route is not work.original_route


@pytest.mark.advanced
@pytest.mark.parametrize(("parts", "expected"), [
    ((), None),
    (("home",), None),
    (("home", "cart"), ("home", [], "cart")),
    (("app", "item", "42"), ("app", ["item"], "42")),
    (("a", "b", "c", "b", "a"), ("a", ["b", "c", "b"], "a")),
])
def test_split_route(parts, expected):
    result = work.split_route(parts)
    assert type(result) is type(expected)
    assert result == expected


@pytest.mark.advanced
@pytest.mark.parametrize(("events", "target", "start", "stop", "expected"), [
    ((), "open", 0, 3, (0, -1)),
    (("a", "b", "a", "a", "a"), "a", 1, 4, (2, 2)),
    (("a", "b", "a"), "a", 1, 2, (0, -1)),
    (("b", "b", "a", "b"), "b", -3, -1, (1, 1)),
    (("x", "y", "x"), "x", -9, 9, (2, 0)),
    (("a", "b"), "a", 1, 0, (0, -1)),
    (("x", "y"), "z", 0, 2, (0, -1)),
])
def test_match_window(events, target, start, stop, expected):
    result = work.match_window(events, target, start, stop)
    assert type(result) is tuple
    assert result == expected
    assert all(type(number) is int for number in result)
