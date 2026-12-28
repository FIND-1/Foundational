"""第 11 章字典基础练习验收。"""

import pytest

import exercises_11 as work


@pytest.mark.basic
@pytest.mark.parametrize(("name", "expected"), [
    ("has_avatar", True),
    ("has_nickname", False),
    ("theme", None),
    ("font", "auto"),
    ("language", "zh"),
    ("old_keys", ["size"]),
    ("update_result", None),
    ("token", "abc"),
    ("last_pair", ("last", 3)),
])
def test_field(name, expected):
    actual = getattr(work, name)
    if actual is Ellipsis:
        pytest.skip(f"待完成：{name}")
    assert type(actual) is type(expected)
    assert actual == expected
    if name in ("has_avatar", "has_nickname"):
        assert work.response == {"avatar": None, "label": "nickname"}
    elif name in ("theme", "font"):
        assert work.settings == {"theme": None}
    elif name == "language":
        assert work.profile == {"name": "Rain", "lang": "zh"}
    elif name == "update_result":
        assert work.options is work.original
        assert work.options == {"size": 16, "mode": "dark"}
    elif name == "token":
        assert "token" not in work.cache
    elif name == "last_pair":
        assert "last" not in work.cache
        assert work.cache["first"] == 4


@pytest.mark.basic
def test_live_keys(monkeypatch):
    keys: object = work.live_keys
    if keys is Ellipsis:
        pytest.skip("待完成：live_keys")
    assert isinstance(keys, type({}.keys()))
    assert list(keys) == list(work.options)
    monkeypatch.setitem(work.options, "extra", True)
    assert list(keys) == list(work.options)


@pytest.mark.basic
def test_buckets():
    if work.buckets is Ellipsis:
        pytest.skip("待完成：buckets")
    assert type(work.buckets) is dict
    assert work.buckets == {"ui": [], "api": []}
    assert work.buckets["ui"] is not work.buckets["api"]
