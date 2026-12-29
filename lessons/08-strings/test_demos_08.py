"""按路径加载第 8 章 Demo，检查内容与实际输出。"""

import importlib.util
from pathlib import Path

import pytest


def load_demo(filename):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(path.stem, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"无法加载 Demo：{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_escape(capsys):
    demo = load_demo("01_escape_demo.py")
    assert demo.lines == "line1 line2 line3"
    assert demo.backspace == "Hello,\x08 world!"
    assert demo.progress == "google runoob taobao\r123456"
    output = capsys.readouterr().out
    assert "换行： Hello, world!\nHow are you?\n" in output
    assert "制表： Hello, world!\tHow are you?\n" in output
    assert r"回车： 'google runoob taobao\r123456'" in output
    assert "同一字符： A A 65\n" in output
    assert "换行与原始文本的长度： 1 2\n" in output


def test_format(capsys):
    demo = load_demo("02_format_demo.py")
    assert demo.legacy == demo.message == demo.direct == "我叫 小明 今年 10 岁!"
    assert demo.label == "#007 ￥3.50"
    output = capsys.readouterr().out
    assert "字段宽度： |  3.50|\n" in output
    assert '\n  <input type="button" value="Back">\n' in output
    assert "调试： x+1=2\n" in output
    assert "超过宽度： 1234\n" in output
    with pytest.raises(ValueError):
        _ = "%p" % 1


def test_methods(capsys):
    demo = load_demo("03_methods_demo.py")
    assert (demo.first, demo.last) == (3, 8)
    assert demo.fields == ["time", "09:30=local"]
    assert demo.slug == "web-api"
    output = capsys.readouterr().out.splitlines()
    assert "查找点号下标： 0 -1" in output
    assert "下标判断： True False" in output
    assert "包含点号： True False" in output
    assert "未命中： -1" in output
    assert "按空格： ['', '', 'web', '', 'api', '']" in output
    assert "按行： ['web', 'api']" in output
    assert r"含行尾： ['web\r\n', 'api\n']" in output
    assert "两端字符集合： X" in output
    assert "符号位置： -007" in output
    assert "替换和删除： 前端,Python" in output
    assert "上标： False True True" in output
    assert "汉字： False False True" in output
    with pytest.raises(ValueError):
        demo.filename.index("/")


@pytest.mark.parametrize("fields", [["web", 1], [None, "api"]])
def test_join_rejects_non_strings(fields):
    with pytest.raises(TypeError):
        "-".join(fields)
