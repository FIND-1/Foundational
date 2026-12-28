"""第 11 章字典练习验收。"""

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


@pytest.mark.advanced
@pytest.mark.parametrize(("defaults", "overrides", "expected"), [
    ({}, {}, {}),
    ({"lang": "zh"}, {}, {"lang": "zh"}),
    ({}, {"size": 12}, {"size": 12}),
    (
        {"theme": "dark", "size": 12, "lang": "zh"},
        {"debug": False, "size": 0, "theme": None, "label": ""},
        {"theme": None, "size": 0, "lang": "zh", "debug": False, "label": ""},
    ),
    (
        {"enabled": True, "name": "user"},
        {"enabled": False, "name": ""},
        {"enabled": False, "name": ""},
    ),
])
def test_merge_settings(defaults, overrides, expected):
    before = list(defaults.items()), list(overrides.items())
    result = work.merge_settings(defaults, overrides)
    assert type(result) is dict
    assert result is not defaults and result is not overrides
    assert list(result.items()) == list(expected.items())
    assert all(type(result[key]) is type(value) for key, value in expected.items())
    assert (list(defaults.items()), list(overrides.items())) == before


@pytest.mark.advanced
def test_merge_nested_values():
    defaults = {"tags": ["ui"], "layout": {"width": 8}}
    overrides = {"layout": {"height": 4}}
    result = work.merge_settings(defaults, overrides)
    assert result["tags"] is defaults["tags"]
    assert result["layout"] is overrides["layout"]
    assert defaults == {"tags": ["ui"], "layout": {"width": 8}}
    assert overrides == {"layout": {"height": 4}}


@pytest.mark.advanced
@pytest.mark.parametrize(("records", "expected"), [
    ([], {}),
    ([("GET", "/", 304)], {("GET", "/"): [304]}),
    (
        [
            ("POST", "/cart", 201),
            ("GET", "/cart", 200),
            ("POST", "/cart", 400),
            ("GET", "/", 404),
            ("POST", "/cart", 201),
        ],
        {("POST", "/cart"): [201, 400, 201], ("GET", "/cart"): [200], ("GET", "/"): [404]},
    ),
])
def test_group_requests(records, expected):
    before = records.copy()
    result = work.group_requests(records)
    assert type(result) is dict
    assert list(result.items()) == list(expected.items())
    assert records == before


@pytest.mark.advanced
@pytest.mark.parametrize(("events", "expected"), [
    ([], {}),
    ([("home", "click")], {"home": {"click": 1}}),
    (
        [("home", "view"), ("cart", "view"), ("home", "click"), ("home", "view")],
        {"home": {"view": 2, "click": 1}, "cart": {"view": 1}},
    ),
])
def test_count_events(events, expected):
    before = events.copy()
    result = work.count_events(events)
    assert type(result) is dict
    assert result == expected
    for counts in result.values():
        assert type(counts) is dict
        assert all(type(value) is int for value in counts.values())
    assert events == before


@pytest.mark.advanced
def test_independent_groups():
    groups = work.group_requests([("GET", "/", 200), ("GET", "/app", 200)])
    assert groups[("GET", "/")] is not groups[("GET", "/app")]


@pytest.mark.advanced
def test_independent_pages():
    pages = work.count_events([("home", "click"), ("app", "click")])
    assert pages["home"] is not pages["app"]
