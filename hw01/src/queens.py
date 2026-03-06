from typing import List

def solve_n_queens(n: int) -> List[List[int]]:
    """
    求解N皇后问题，返回所有合法的皇后摆放方案
    :param n: 棋盘大小（n x n），正整数
    :return: 所有合法方案的列表，每个方案是一个列表，如[1,3,0,2]表示：
             - 第0行皇后在第1列
             - 第1行皇后在第3列
             - 第2行皇后在第0列
             - 第3行皇后在第2列
    核心算法：回溯法
    规则：任意两个皇后不能出现在同一行、同一列、同一对角线
    """
    # 存储所有合法的摆放方案
    solutions = []
    # 初始化皇后位置列表，queens[row] = col 表示第row行皇后在col列
    # 初始值设为-1，表示该位置未放置皇后
    queens = [-1] * n

    def is_safe(row: int, col: int) -> bool:
        """
        检查在第row行第col列放置皇后是否安全（无冲突）
        :param row: 当前要放置皇后的行索引
        :param col: 当前要放置皇后的列索引
        :return: 布尔值，True表示安全，False表示有冲突
        """
        # 检查当前列是否已有皇后（遍历当前行之前的所有行）
        for r in range(row):
            # 1. 同一列冲突：之前行的皇后列位置等于当前列
            if queens[r] == col:
                return False
            # 2. 对角线冲突：行差的绝对值等于列差的绝对值
            # 解释：对角线的两个点满足 |r1 - r2| = |c1 - c2|
            if abs(row - r) == abs(col - queens[r]):
                return False
        # 无冲突则返回安全
        return True

    def backtrack(current_row: int) -> None:
        """
        回溯递归函数，逐行尝试放置皇后
        :param current_row: 当前要处理的行索引
        """
        # 递归终止条件：所有行都成功放置皇后（找到一个合法解）
        if current_row == n:
            # 复制当前皇后位置列表，避免后续回溯修改已保存的解
            solutions.append(queens.copy())
            return

        # 遍历当前行的所有列，尝试放置皇后
        for current_col in range(n):
            # 如果当前位置安全，则放置皇后
            if is_safe(current_row, current_col):
                queens[current_row] = current_col  # 放置皇后
                backtrack(current_row + 1)         # 递归处理下一行
                queens[current_row] = -1           # 回溯：撤销当前行的皇后放置

    # 从第0行开始回溯求解
    backtrack(0)
    return solutions

# ==================== 示例运行与输出 ====================
if __name__ == "__main__":
    # 示例1：求解4皇后问题（预期有2个合法解）
    n4 = 4
    solutions4 = solve_n_queens(n4)
    print(f"=== {n4}皇后问题求解结果 ===")
    print(f"合法解数量：{len(solutions4)}")
    print(f"所有合法方案：{solutions4}\n")

    # 示例2：求解8皇后问题（预期有92个合法解）
    n8 = 8
    solutions8 = solve_n_queens(n8)
    print(f"=== {n8}皇后问题求解结果 ===")
    print(f"合法解数量：{len(solutions8)}")
    # 仅打印前3个解（避免输出过长），展示格式
    print(f"前3个合法方案：{solutions8[:3]}")

    # 可选：将方案可视化（便于验证）
    def visualize_solution(solution: List[int]) -> None:
        """将单个皇后摆放方案可视化为棋盘"""
        n = len(solution)
        for col in solution:
            row_str = ["."] * n
            row_str[col] = "Q"
            print(" ".join(row_str))
        print()

    # 可视化4皇后的第一个解
    print("\n=== 4皇后第一个解的可视化 ===")
    visualize_solution(solutions4[0])