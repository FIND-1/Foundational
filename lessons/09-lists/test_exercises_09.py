"""第 9 章列表练习验收。"""

import pytest

import exercises_09 as work


@pytest.mark.basic
@pytest.mark.parametrize(("name", "expected"), [
    ("queue_result", None),
    ("removed_label", "todo"),
    ("sample_copy", [2, 10, 12]),
    ("sample_sort_result", None),
])
def test_field(name, expected):
    actual = getattr(work, name)
    if actual is Ellipsis:
        pytest.skip(f"待完成：{name}")
    assert type(actual) is type(expected)
    assert actual == expected


@pytest.mark.basic
@pytest.mark.parametrize(("list_name", "alias_name", "result_name", "expected"), [
    ("queue", "queue_alias", "queue_result", ["login", "search", "profile", "logout"]),
    ("labels", "labels_alias", "removed_label", ["review", "release"]),
])
def test_in_place_edit(list_name, alias_name, result_name, expected):
    if getattr(work, result_name) is Ellipsis:
        pytest.skip(f"待完成：{result_name}")
    current = getattr(work, list_name)
    assert current is getattr(work, alias_name)
    assert current == expected


@pytest.mark.basic
def test_sort_copy_preserves_source():
    if work.sample_copy is Ellipsis:
        pytest.skip("待完成：sample_copy")
    assert work.sample_copy is not work.samples
    assert work.samples == [12, 2, 10]


@pytest.mark.advanced
@pytest.mark.parametrize(("tasks", "name", "expected"), [
    (["docs", "build", "lint", "build"], "build", ["build", "docs", "lint", "build"]),
    (["docs", "lint"], "docs", ["docs", "lint"]),
    (["docs", "lint"], "deploy", ["docs", "lint"]),
    ([], "build", []),
])
def test_promote_task(tasks, name, expected):
    original = tasks.copy()
    result = work.promote_task(tasks, name)
    assert isinstance(result, list)
    assert result is not tasks
    assert result == expected
    assert tasks == original
