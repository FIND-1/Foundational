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
