"""对照第 12 章 Demo 行尾注释检查所有输出。"""

import importlib.util
from pathlib import Path

import pytest


@pytest.mark.parametrize("filename, expected", [
    ("01_set_ops_demo.py", [
        "按数值升序： [1, 2, 3, 4]",
        "按首次出现： [3, 1, 2, 4]",
        "仅左侧： [1, 2]",
        "仅右侧： [5, 6]",
        "并集： [1, 2, 3, 4, 5, 6]",
        "交集： [3, 4]",
        "差集： [1, 2]",
        "对称差集： [1, 2, 5, 6]",
        "左侧未变： [1, 2, 3, 4]",
        "平方： [1, 4, 9, 16, 25]",
        "排除 abc： ['d', 'r']",
        "扩展名： ['css', 'ts']",
    ]),
    ("02_set_edit_demo.py", [
        "站点： ['Facebook', 'Google', 'Runoob', 'Taobao']",
        "批量添加： [1, 2, 3, 4, 5, 6, 7, 8, 9]",
        "字符串： ['i', 'u', 'ui', 'web']",
        "直接构造： ['a', 'b']",
        "加入键： [1, 2, 'a', 'b']",
        "再加入值： [1, 10, 2, 20, 'a', 'b']",
        "保留站点： ['Google', 'Runoob']",
        "已移除： True 3",
        "添加前： 3",
        "重复添加后： 3",
        "清空后： set() 0",
        "成员： True False True",
        "子集、超集、不相交： True True True",
        "包含： True True True True",
        "相等： True False",
        "工具齐全： True",
        "命中禁用项： False",
        "冻结后： [1, 2, 3] <class 'frozenset'>",
        "并集与交集： [1, 2, 3, 4, 5] [3]",
        "内层集合数： 2",
        "等值元素数： 1",
        "去掉 1： [2, 3, 4]",
        "保留共有项： [2, 3]",
        "对称差更新： [2, 4] [1, 2, 3, 4]",
        "新增工具： ['browser', 'code', 'search']",
        "移除工具： ['browser', 'search']",
        "限制范围： ['search']",
        "切换工具： ['draw']",
        "指定项缺失： ['search']",
        "空集无法取出： 0",
    ]),
    ("03_agent_sets_demo.py", [
        "浅拷贝共享选项： True",
        "局部工具： ['code', 'draw', 'search']",
        "局部复制共享记忆： True",
        "会话工具： ['browser', 'code', 'search']",
        "原工具： ['code', 'search']",
        "记忆开关： {'enabled': False} {'enabled': True}",
        "只读查询： None 0",
        "下标查询： set() 1",
        "两种分组相同： True",
        "GPT 用过： ['code', 'search']",
        "Claude 用过： ['code']",
        "混用字段后的错误总量： 101",
        "GPT 状态： {'success': 1, 'failed': 0, 'timeout': 1, 'tokens': 1}",
        "GPT 总量： 200",
    ]),
])
def test_demo(filename, expected, capsys):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(path.stem, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert capsys.readouterr().out.splitlines() == expected

    if filename == "03_agent_sets_demo.py":
        assert module.summarize_usage([]) == {}
        assert module.summary["Claude"] == {
            "statuses": {"success": 0, "failed": 0, "cancelled": 1},
            "tokens": 0,
        }
        assert module.groups["GPT"] is not module.groups["Claude"]
        assert module.local["options"]["tools"] is not module.config["options"]["tools"]
        assert module.session["options"]["memory"] is not module.config["options"]["memory"]
