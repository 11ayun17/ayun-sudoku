import random
import time
#这个是基于终端制作的数独

class Sudoku:
    """数独核心类：棋盘管理、验证、求解"""

    def __init__(self, board=None):
        if board is None:
            self.board = [[0] * 9 for _ in range(9)]
        else:
            self.board = [row[:] for row in board]
        self.initial_board = [row[:] for row in self.board]
        # 候选数矩阵，每个格子一个集合
        self.candidates = [[set() for _ in range(9)] for _ in range(9)]

    def copy(self):
        new_sudoku = Sudoku(self.board)
        new_sudoku.initial_board = [row[:] for row in self.initial_board]
        # 复制候选数
        new_sudoku.candidates = [[set(cell) for cell in row] for row in self.candidates]
        return new_sudoku

    def is_initial(self, row, col):
        return self.initial_board[row][col] != 0

    def is_valid_move(self, row, col, value):
        if value == 0:
            return True
        for c in range(9):
            if c != col and self.board[row][c] == value:
                return False
        for r in range(9):
            if r != row and self.board[r][col] == value:
                return False
        box_row, box_col = (row // 3) * 3, (col // 3) * 3
        for r in range(box_row, box_row + 3):
            for c in range(box_col, box_col + 3):
                if (r != row or c != col) and self.board[r][c] == value:
                    return False
        return True

    def is_valid_board(self):
        for row in range(9):
            for col in range(9):
                val = self.board[row][col]
                if val != 0 and not self.is_valid_move(row, col, val):
                    return False
        return True

    def is_complete(self):
        for row in range(9):
            for col in range(9):
                if self.board[row][col] == 0:
                    return False
        return self.is_valid_board()

    def find_empty(self):
        for row in range(9):
            for col in range(9):
                if self.board[row][col] == 0:
                    return row, col
        return None

    def solve(self):
        empty = self.find_empty()
        if empty is None:
            return True
        row, col = empty
        for num in range(1, 10):
            if self.is_valid_move(row, col, num):
                self.board[row][col] = num
                if self.solve():
                    return True
                self.board[row][col] = 0
        return False

    def has_unique_solution(self):
        solutions = [0]

        def count_solutions(sudoku):
            if solutions[0] > 1:
                return
            empty = sudoku.find_empty()
            if empty is None:
                solutions[0] += 1
                return
            row, col = empty
            for num in range(1, 10):
                if sudoku.is_valid_move(row, col, num):
                    sudoku.board[row][col] = num
                    count_solutions(sudoku)
                    sudoku.board[row][col] = 0
                    if solutions[0] > 1:
                        return

        temp = self.copy()
        count_solutions(temp)
        return solutions[0] == 1

    # 切换候选数
    def toggle_candidate(self, row, col, num):
        """切换指定格子的某个候选数（手动标记）"""
        if self.board[row][col] != 0:
            return
        if num in self.candidates[row][col]:
            self.candidates[row][col].remove(num)
        else:
            self.candidates[row][col].add(num)

    # 清空候选数
    def clear_candidates(self, row, col):
        """清空指定格子的所有候选数"""
        self.candidates[row][col].clear()

    def display(self, show_candidates=False):
        """显示棋盘，可选择是否显示候选数"""
        if not show_candidates:
            self._display_normal()
        else:
            self._display_with_candidates()

    def _display_normal(self):
        """原有的普通显示方式"""
        print("\n      1 2 3   4 5 6   7 8 9")
        print("    ┌───────┬───────┬───────┐")
        for row in range(9):
            if row == 3 or row == 6:
                print("    ├───────┼───────┼───────┤")
            line = f"  {row + 1} │"
            for col in range(9):
                val = self.board[row][col]
                if val == 0:
                    line += " ·"
                elif self.is_initial(row, col):
                    line += f" \033[1;36m{val}\033[0m"
                else:
                    line += f" \033[1;32m{val}\033[0m"
                if col == 2 or col == 5:
                    line += " │"
                elif col == 8:
                    line += " │"
            print(line)
        print("    └───────┴───────┴───────┘")
        print("  (\033[1;36m青色\033[0m=初始给定  \033[1;32m绿色\033[0m=玩家填入)\n")

    def _display_with_candidates(self):
        """显示带候选数的棋盘"""
        print("\n" + "=" * 57)
        print("                   候选数模式")
        print("=" * 57)
        for row in range(9):
            if row % 3 == 0 and row != 0:
                print("    " + "-" * 50)
            # 每个大行分3个小行显示
            for sub_row in range(3):
                line = ""
                if sub_row == 1:
                    line += f"  {row + 1} "
                else:
                    line += "    "
                for col in range(9):
                    if col % 3 == 0:
                        line += "│"
                    val = self.board[row][col]
                    if val != 0:
                        # 已填数字
                        if sub_row == 1:
                            if self.is_initial(row, col):
                                line += f"  \033[1;36m{val}\033[0m  "
                            else:
                                line += f"  \033[1;32m{val}\033[0m  "
                        else:
                            line += "     "
                    else:
                        # 空格显示候选数
                        cands = self.candidates[row][col]
                        if not cands:
                            if sub_row == 1:
                                line += "  ·  "
                            else:
                                line += "     "
                        else:
                            nums = [str(i) if i in cands else " " for i in range(1, 10)]
                            if sub_row == 0:
                                line += f" {nums[0]}{nums[1]}{nums[2]} "
                            elif sub_row == 1:
                                line += f" {nums[3]}{nums[4]}{nums[5]} "
                            else:
                                line += f" {nums[6]}{nums[7]}{nums[8]} "

                    if col == 8:
                        line += "│"

                print(line)

            if row == 8:
                print("    " + "-" * 50)

        print("\n  候选数显示: 每个空格中显示手动标记的候选数字")
        print("  (\033[1;36m青色\033[0m=初始给定  \033[1;32m绿色\033[0m=玩家填入)\n")


class SudokuGenerator:
    """数独谜题生成器"""

    @staticmethod
    def generate_full_board():
        sudoku = Sudoku()
        SudokuGenerator._fill_board(sudoku)
        return sudoku

    @staticmethod
    def _fill_board(sudoku):
        empty = sudoku.find_empty()
        if empty is None:
            return True
        row, col = empty
        nums = list(range(1, 10))
        random.shuffle(nums)
        for num in nums:
            if sudoku.is_valid_move(row, col, num):
                sudoku.board[row][col] = num
                if SudokuGenerator._fill_board(sudoku):
                    return True
                sudoku.board[row][col] = 0
        return False

    @staticmethod
    def generate_puzzle(difficulty="medium"):
        full = SudokuGenerator.generate_full_board()
        puzzle = full.copy()
        puzzle.initial_board = [row[:] for row in puzzle.board]

        difficulty_map = {
            "easy": (36, 45),
            "medium": (28, 35),
            "hard": (22, 27),
        }
        min_clues, max_clues = difficulty_map.get(difficulty, (28, 35))
        target_clues = random.randint(min_clues, max_clues)
        cells_to_remove = 81 - target_clues

        positions = [(r, c) for r in range(9) for c in range(9)]
        random.shuffle(positions)

        removed = 0
        for row, col in positions:
            if removed >= cells_to_remove:
                break
            backup = puzzle.board[row][col]
            puzzle.board[row][col] = 0
            if puzzle.has_unique_solution():
                puzzle.initial_board[row][col] = 0
                removed += 1
            else:
                puzzle.board[row][col] = backup

        puzzle.initial_board = [row[:] for row in puzzle.board]
        return puzzle


class SudokuGame:
    """数独游戏交互界面"""

    def __init__(self):
        self.sudoku = None
        self.history = []
        self.show_candidates = False

    def run(self):
        while True:
            self._show_menu()
            choice = input("请选择操作 (1-3): ").strip()
            if choice == "1":
                self._new_game()
            elif choice == "2":
                self._help()
            elif choice == "3":
                print("\n感谢使用，再见！\n")
                break
            else:
                print("无效选择，请重新输入。")

    def _show_menu(self):
        print("\n" + "=" * 50)
        print("           数独游戏 - Sudoku")
        print("=" * 50)
        print("  1. 开始新游戏")
        print("  2. 操作说明")
        print("  3. 退出")
        print("=" * 50)

    def _new_game(self):
        print("\n选择难度：")
        print("  1. 简单 (easy)")
        print("  2. 中等 (medium)")
        print("  3. 困难 (hard)")
        diff_choice = input("请选择 (1-3，默认2): ").strip()
        diff_map = {"1": "easy", "2": "medium", "3": "hard"}
        difficulty = diff_map.get(diff_choice, "medium")

        print(f"\n正在生成 {difficulty} 难度的数独谜题...")
        self.sudoku = SudokuGenerator.generate_puzzle(difficulty)
        self.history = []
        self.show_candidates = False
        print("谜题生成完毕！")
        self._play_game()

    def _play_game(self):
        if self.sudoku is None:
            print("没有可用的谜题，请先开始新游戏。")
            return

        while True:
            self.sudoku.display(show_candidates=self.show_candidates)

            print("操作:")
            print("  填入数字: '行 列 数字' (如 '7 2 4')")
            print("  候选数操作: 'c 行 列 数字' (如 'c 5 3 7' 切换候选数)")
            print("  切换显示: 'v' (切换候选数显示模式)")
            print("  其他: 'u' 撤销  's' 求解  'q' 返回菜单")

            cmd = input("> ").strip().lower()

            if cmd == "q":
                break
            elif cmd == "s":
                print("\n正在求解...")
                solution = self.sudoku.copy()
                start_time = time.time()
                if solution.solve():
                    elapsed = time.time() - start_time
                    print(f"求解成功！耗时 {elapsed:.4f} 秒")
                    solution.display()
                else:
                    print("该谜题无解！")
                input("按回车继续...")
                continue
            elif cmd == "u":
                if self.history:
                    row, col, old_val = self.history.pop()
                    self.sudoku.board[row][col] = old_val
                    print(f"已撤销 ({row + 1}, {col + 1}) 的操作。")
                else:
                    print("没有可撤销的操作。")
                continue
            elif cmd == "v":
                self.show_candidates = not self.show_candidates
                if self.show_candidates:
                    print("已切换到候选数显示模式。")
                else:
                    print("已切换到普通显示模式。")
                continue

            # 处理候选数操作
            if cmd.startswith("c "):
                parts = cmd[2:].split()
                if len(parts) != 3:
                    print("格式错误，请输入 'c 行 列 数字'。")
                    continue
                try:
                    row, col, num = int(parts[0]), int(parts[1]), int(parts[2])
                except ValueError:
                    print("请输入有效的数字。")
                    continue

                if not (1 <= row <= 9 and 1 <= col <= 9 and 1 <= num <= 9):
                    print("行和列范围 1-9，数字范围 1-9。")
                    continue

                row -= 1
                col -= 1

                if self.sudoku.board[row][col] != 0:
                    print("该位置已填入数字，无法设置候选数。")
                    continue

                self.sudoku.toggle_candidate(row, col, num)
                if num in self.sudoku.candidates[row][col]:
                    print(f"已在 ({row + 1}, {col + 1}) 添加候选数 {num}。")
                else:
                    print(f"已在 ({row + 1}, {col + 1}) 移除候选数 {num}。")

                if not self.show_candidates:
                    print("提示: 输入 'v' 可切换到候选数显示模式查看。")
                continue

            # 处理普通填入操作
            parts = cmd.split()
            if len(parts) != 3:
                print("格式错误，请输入 '行 列 数字'。")
                continue
            try:
                row, col, val = int(parts[0]), int(parts[1]), int(parts[2])
            except ValueError:
                print("请输入有效的数字。")
                continue

            if not (1 <= row <= 9 and 1 <= col <= 9 and 0 <= val <= 9):
                print("行和列范围 1-9，数字范围 0-9（0表示清空）。")
                continue

            row -= 1
            col -= 1

            if self.sudoku.is_initial(row, col):
                print("该位置是初始给定数字，不可修改！")
                continue

            old_val = self.sudoku.board[row][col]
            self.sudoku.board[row][col] = val

            if val != 0 and not self.sudoku.is_valid_move(row, col, val):
                print(f"警告：数字 {val} 与同行/列/宫中的数字冲突！")

            self.history.append((row, col, old_val))

            if self.sudoku.is_complete():
                self.sudoku.display()
                print("\n🎉 恭喜你完成了数独！🎉\n")
                break

    def _help(self):
        print("\n" + "-" * 50)
        print("  操作说明")
        print("-" * 50)
        print("  游戏规则：")
        print("  - 在 9×9 的网格中填入数字 1-9")
        print("  - 每行、每列、每个 3×3 宫内数字不能重复")
        print("  - 青色数字为初始给定，不可修改")
        print("  - 绿色数字为玩家填入")
        print()
        print("  操作方式：")
        print("  - 填入数字: 行 列 数字 (如 '2 3 5')")
        print("  - 候选数操作: c 行 列 数字 (如 'c 5 3 7')")
        print("  - 切换显示: v (在普通模式和候选数模式间切换)")
        print("  - 撤销: u")
        print("  - 求解: s")
        print("  - 返回菜单: q")
        print()
        print("  候选数功能说明：")
        print("  - 使用 'c 行 列 数字' 可手动添加/移除候选数")
        print("  - 使用 'v' 可查看候选数显示（每个空格显示小数字）")
        print("  - 候选数可帮助推理，是数独解题的重要技巧")
        print("-" * 50)


def main():
    game = SudokuGame()
    game.run()


if __name__ == "__main__":
    main()


    def _display_with_candidates(self):
        for row in range(9):
            # 每个格子拆成3小行显示（对应数字1-3, 4-6, 7-9）
            for sub_row in range(3):
                line = ""
                for col in range(9):
                    if self.board[row][col] != 0:
                        # 已填数字：只在中间行显示
                        if sub_row == 1:
                            line += f"  {self.board[row][col]}  "
                        else:
                            line += "     "
                    else:
                        # 空格：显示候选数
                        cands = self.candidates[row][col]
                        # 生成1-9的字符数组，有候选数显示数字否则空格
                        nums = [str(i) if i in cands else " " for i in range(1, 10)]

                        if sub_row == 0:
                            line += f" {nums[0]}{nums[1]}{nums[2]} "  # 1 2 3
                        elif sub_row == 1:
                            line += f" {nums[3]}{nums[4]}{nums[5]} "  # 4 5 6
                        else:
                            line += f" {nums[6]}{nums[7]}{nums[8]} "  # 7 8 9
                print(line)