"""第 12 章集合练习验收。"""

import pytest

import exercises_12 as work


@pytest.mark.basic
@pytest.mark.parametrize(("name", "expected"), [
    ("history", ["/docs", "/", "/api"]),
    ("normalized", {"ui", "api"}),
    ("missing", {"edit", "share"}),
    ("add_result", None),
    ("update_result", None),
    ("expired_result", None),
    ("discard_result", None),
    ("strict_subset", False),
    ("allowed", True),
])
def test_field(name, expected):
    value = getattr(work, name)
    if value is Ellipsis:
        pytest.skip(f"待完成：{name}")
    assert type(value) is type(expected)
    assert value == expected
    if name == "history":
        assert work.routes == ["/docs", "/", "/docs", "/api", "/"]
    elif name == "missing":
        assert work.required == {"read", "edit", "share"}
        assert work.granted == ["read", "export", "read"]
    elif name in ("add_result", "update_result"):
        assert work.tags is work.original
        wanted = {"html"}
        if work.add_result is not Ellipsis:
            wanted.add("css")
        if work.update_result is not Ellipsis:
            wanted.update(["js", "ts"])
        assert work.tags == wanted
    elif name == "expired_result":
        assert work.pending == {"home", "docs"}


@pytest.mark.advanced
@pytest.mark.parametrize(("before", "after", "expected"), [
    (["a", "b"], ["b", "c", "c"], ({"c"}, {"a"})),
    ([], ["x"], ({"x"}, set())),
    (["x", "x"], [], (set(), {"x"})),
    (["x", "y"], ["y", "x"], (set(), set())),
    ([], [], (set(), set())),
])
def test_diff_routes(before, after, expected):
    inputs = before.copy(), after.copy()
    result = work.diff_routes(before, after)
    assert result == expected
    added, removed = result
    assert type(added) is set and type(removed) is set
    assert (before, after) == inputs


@pytest.mark.advanced
@pytest.mark.parametrize(("granted", "required", "blocked", "expected"), [
    (set(), set(), set(), True),
    ({"edit"}, {"edit"}, {"ban"}, True),
    ({"edit", "read"}, {"read"}, set(), True),
    ({"read"}, {"edit", "read"}, set(), False),
    ({"ban"}, set(), {"ban"}, False),
    ({"edit"}, {"edit"}, {"edit"}, False),
])
def test_can_publish(granted, required, blocked, expected):
    inputs = granted.copy(), required.copy(), blocked.copy()
    assert work.can_publish(granted, required, blocked) is expected
    assert (granted, required, blocked) == inputs
