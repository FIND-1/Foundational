"""第 8 章字符串练习验收。"""

import pytest

import exercises_08 as work


@pytest.mark.basic
@pytest.mark.parametrize(("name", "expected"), [
    ("build_message", "构建 #0023 耗时 1.50s"),
    ("extension_dot", 9),
    ("query_start", -1),
    ("tag", "web-api"),
    ("pair", ["origin", "https://example.com:8080"]),
    ("path", "docs/python/strings"),
])
def test_field(name, expected):
    actual = getattr(work, name)
    if actual is Ellipsis:
        pytest.skip(f"待完成：{name}")
    assert type(actual) is type(expected)
    assert actual == expected


@pytest.mark.advanced
@pytest.mark.parametrize(("text", "expected"), [
    ("Content-Type: text/html", ("content-type", "text/html")),
    ("  Host \t: EXAMPLE.org:8080  ", ("host", "EXAMPLE.org:8080")),
    ("X-Note: A  B:C:D", ("x-note", "A  B:C:D")),
    ("X-Empty:\t", ("x-empty", "")),
    ("missing delimiter", None),
    ("  : value", None),
    ("", None),
])
def test_parse_header(text, expected):
    assert work.parse_header(text) == expected
