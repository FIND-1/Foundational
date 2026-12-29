"""第 11 章示例自检。"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pytest


def load_demo(name):
    spec = spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    if spec is None or spec.loader is None:
        raise ImportError(f"无法加载 Demo：{name}")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_edit():
    demo = load_demo("01_dict_edit_demo")
    assert demo.alias == {}
    assert demo.result is None
    assert not hasattr(demo, "student")
    assert len(demo.labels) == 1
    assert demo.labels[1] == "新"


def test_nested_values():
    demo = load_demo("02_dict_methods_demo")
    assert demo.config == {"tags": ["ui", "api"]}
    assert demo.draft["mode"] == "dev"
    assert demo.config["tags"] is demo.draft["tags"]
    assert demo.shared["web"] is demo.shared["app"]
    assert demo.manual == demo.queues
    assert demo.manual["web"] is not demo.manual["app"]
    assert demo.queues["web"] is not demo.queues["app"]
    assert demo.queues == {"web": ["bug"], "app": []}


def test_views_and_removals(capsys):
    demo = load_demo("02_dict_methods_demo")
    output = capsys.readouterr().out
    assert "只读结果： None None" in output
    assert "临时语言： zh" in output
    assert "键是否存在： True False" in output
    assert "保留空值： None" in output
    assert "最后插入的项： ('size', 14)" in output
    assert demo.snapshot == [("theme", None)]
    assert demo.language == "zh"
    assert demo.result is None
    assert list(demo.view) == [("theme", "auto")]
    with pytest.raises(KeyError):
        demo.prefs.pop("lang")


def test_merge():
    demo = load_demo("02_dict_methods_demo")
    assert demo.merged == {"size": 16, "lang": "zh"}
    assert demo.base == {"size": 18}
