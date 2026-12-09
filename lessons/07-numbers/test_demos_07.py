"""按路径加载第 7 章 Demo 并验证输出。"""

import importlib.util
from pathlib import Path

import pytest


@pytest.mark.parametrize("filename", ["01_number_math_demo.py", "02_random_trig_demo.py"])
def test_demo(filename, capsys):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    lines = capsys.readouterr().out.splitlines()
    if filename.startswith("01"):
        assert lines == ["8 7", "7", "3.5", "3 3.0", "3.0", "-3 -4", "(-0.5, -3.0)", "2 4"]
    else:
        assert lines[0] == module.card and module.card in ("A", "B", "C")
        assert module.draw in (2, 4, 6)
        assert sorted(module.cards) == ["A", "B", "C"]
        assert module.result is None
        assert lines[3:5] == ["1.0", "5.0"]
