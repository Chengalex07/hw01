import sys
import os
import pytest

# 添加上级 src 目录到 Python 路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from queens import solve_n_queens  # 现在可以正常导入了

# 测试用例：验证不同n值的解数量是否符合预期
@pytest.mark.parametrize("n, expected_count", [
    (1, 1),    # 1皇后：只有1个解
    (2, 0),    # 2皇后：无解
    (3, 0),    # 3皇后：无解
    (4, 2),    # 4皇后：2个解（经典场景）
    (8, 92)    # 8皇后：92个解（经典场景）
])
def test_solve_n_queens_count(n, expected_count):
    """测试solve_n_queens返回的解数量是否正确"""
    solutions = solve_n_queens(n)
    assert len(solutions) == expected_count, \
        f"n={n}时，预期解数量{expected_count}，实际得到{len(solutions)}"

# 额外测试：验证4皇后的具体解是否符合规则（避免解格式错误）
def test_solve_n_queens_4_solutions():
    """测试4皇后的具体解是否合法且格式正确"""
    solutions4 = solve_n_queens(4)
    # 4皇后的合法解只有这2个（顺序可能不同，不影响）
    valid_solutions = [[1,3,0,2], [2,0,3,1]]
    # 检查解的格式：每个解是列表，长度为4，元素是0-3的整数
    for sol in solutions4:
        assert isinstance(sol, list), "解必须是列表类型"
        assert len(sol) == 4, "4皇后的解长度必须为4"
        assert all(0 <= col < 4 for col in sol), "列索引必须在0-3之间"
    # 检查解的内容（不要求顺序）
    assert sorted(solutions4) == sorted(valid_solutions), "4皇后的解不符合预期"