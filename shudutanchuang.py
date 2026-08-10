# Python Tkinter 实现（最终改进版本）
import tkinter as tk
from tkinter import ttk, messagebox
import random
import time

# Sudoku — 核心逻辑：棋盘状态、验证、求解、唯一解检测
class Sudoku:
    def __init__(self, board=None):
        if board:
            self.board = [row[:] for row in board]
        else:
            self.board = [[0] * 9 for _ in range(9)]
        self.initial_board = [[0] * 9 for _ in range(9)]
        self.pencil_marks = [[set() for _ in range(9)] for _ in range(9)]

    def copy(self):
        """深拷贝当前棋盘"""
        new = Sudoku()
        new.board = [row[:] for row in self.board]
        new.initial_board = [row[:] for row in self.initial_board]
        new.pencil_marks = [[set(cell) for cell in row] for row in self.pencil_marks]
        return new

    def set_initial(self, puzzle):
        """设置初始题目"""
        self.board = [row[:] for row in puzzle]
        self.initial_board = [row[:] for row in puzzle]
        self.pencil_marks = [[set() for _ in range(9)] for _ in range(9)]

    def is_initial(self, row, col):
        """判断是否为初始数字（不可修改）"""
        return self.initial_board[row][col] != 0

    def is_valid_move(self, row, col, num):
        """检查在 (row, col) 放置 num 是否满足行/列/宫约束"""
        if num == 0:
            return True
        for c in range(9):
            if c != col and self.board[row][c] == num:
                return False
        for r in range(9):
            if r != row and self.board[r][col] == num:
                return False
        br, bc = (row // 3) * 3, (col // 3) * 3
        for r in range(br, br + 3):
            for c in range(bc, bc + 3):
                if (r != row or c != col) and self.board[r][c] == num:
                    return False
        return True

    def is_complete(self):
        """所有格子均已填满"""
        for r in range(9):
            for c in range(9):
                if self.board[r][c] == 0:
                    return False
        return True

    def find_empty(self):
        """找到第一个空格，返回 (row, col)，无则返回 None"""
        for r in range(9):
            for c in range(9):
                if self.board[r][c] == 0:
                    return (r, c)
        return None

    def solve(self):
        """回溯求解，返回 True/False"""
        empty = self.find_empty()
        if not empty:
            return True
        row, col = empty
        for num in range(1, 10):
            if self.is_valid_move(row, col, num):
                self.board[row][col] = num
                if self.solve():
                    return True
                self.board[row][col] = 0
        return False

    def count_solutions(self, limit=2):
        """计数解的数量，达到 limit 时提前剪枝（用于唯一解验证）"""
        empty = self.find_empty()
        if not empty:
            return 1
        row, col = empty
        count = 0
        for num in range(1, 10):
            if self.is_valid_move(row, col, num):
                self.board[row][col] = num
                count += self.count_solutions(limit - count)
                self.board[row][col] = 0
                if count >= limit:
                    return count
        return count

    def has_unique_solution(self):
        """验证当前棋盘是否有且仅有一个解"""
        return self.count_solutions(2) == 1

    def get_conflicts(self):
        """返回所有冲突格子的 (row, col) 集合"""
        conflicts = set()
        for r in range(9):
            for c in range(9):
                val = self.board[r][c]
                if val != 0 and not self.is_valid_move(r, c, val):
                    conflicts.add((r, c))
        return conflicts

    def toggle_pencil_mark(self, row, col, value):
        """切换候选数：有则删，无则加。已有正式数字则不操作"""
        if self.board[row][col] != 0:
            return
        marks = self.pencil_marks[row][col]
        if value in marks:
            marks.discard(value)
        else:
            marks.add(value)

    def clear_pencil_marks(self, row, col):
        """清空某个格子的所有候选数"""
        self.pencil_marks[row][col].clear()

    def auto_update_pencil_marks(self, row, col, value):
        """正式填入 value 后，清除同行/同列/同宫所有格中的 value 候选数"""
        for c in range(9):
            self.pencil_marks[row][c].discard(value)
        for r in range(9):
            self.pencil_marks[r][col].discard(value)
        br, bc = (row // 3) * 3, (col // 3) * 3
        for r in range(br, br + 3):
            for c in range(bc, bc + 3):
                self.pencil_marks[r][c].discard(value)

# SudokuGenerator — 随机生成完整终盘 + 按难度挖空 + 唯一解验证
class SudokuGenerator:
    @staticmethod
    def generate_full_board():
        """随机回溯填满一个完整的 9×9 数独终盘"""
        board = [[0] * 9 for _ in range(9)]
        SudokuGenerator._fill_board(board)
        return board

    @staticmethod
    def _fill_board(board):
        """随机回溯填满棋盘（random.shuffle 保证终盘的随机性）"""
        # 找第一个空格
        empty = None
        for r in range(9):
            for c in range(9):
                if board[r][c] == 0:
                    empty = (r, c)
                    break
            if empty:
                break
        if not empty:
            return True

        row, col = empty
        nums = list(range(1, 10))
        random.shuffle(nums)

        for num in nums:
            # 内联验证以提高回溯效率
            ok = True
            for c in range(9):
                if board[row][c] == num:
                    ok = False
                    break
            if not ok:
                continue
            for r in range(9):
                if board[r][col] == num:
                    ok = False
                    break
            if not ok:
                continue
            br, bc = (row // 3) * 3, (col // 3) * 3
            for r in range(br, br + 3):
                for c in range(bc, bc + 3):
                    if board[r][c] == num:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue

            board[row][col] = num
            if SudokuGenerator._fill_board(board):
                return True
            board[row][col] = 0

        return False

    @staticmethod
    def generate_puzzle(difficulty="medium"):
        """
        按难度挖空生成题目：
          easy   → 36~45 个提示数
          medium → 28~35 个提示数
          hard   → 22~27 个提示数
        每次挖空后验证唯一解
        """
        full = SudokuGenerator.generate_full_board()
        if difficulty == "easy":
            target = random.randint(36, 45)
        elif difficulty == "medium":
            target = random.randint(28, 35)
        else:
            target = random.randint(22, 27)

        cells_to_remove = 81 - target
        puzzle = [row[:] for row in full]

        positions = [(r, c) for r in range(9) for c in range(9)]
        random.shuffle(positions)

        s = Sudoku()
        removed = 0
        for r, c in positions:
            if removed >= cells_to_remove:
                break
            backup = puzzle[r][c]
            puzzle[r][c] = 0
            s.board = [row[:] for row in puzzle]
            if s.has_unique_solution():
                removed += 1
            else:
                puzzle[r][c] = backup  # 恢复，因为不满足唯一解

        return puzzle

# SudokuGame — Tkinter GUI 主程序
class SudokuGame(tk.Tk):
    # ---- 配色方案 ----
    COLOR_BG = "#f0f4f8"
    COLOR_BOARD_BG = "#ffffff"
    COLOR_RELATED = "#dbeafe"       # 同行/列/宫的浅蓝背景
    COLOR_SELECTED = "#bfdbfe"      # 选中格背景
    COLOR_HOVER = "#e2e8f0"         # 悬停浅灰
    COLOR_INITIAL = "#1a1a2e"       # 初始数字：深色
    COLOR_PLAYER = "#2563eb"        # 玩家填入：蓝色
    COLOR_CONFLICT = "#dc2626"      # 冲突数字：红色
    COLOR_GRID_THIN = "#cbd5e1"     # 宫内细线
    COLOR_GRID_THICK = "#475569"    # 宫间粗线
    COLOR_HIGHLIGHT = "#3b82f6"     # 选中边框蓝

    def __init__(self):
        super().__init__()

        self.title("Sudoku 数独")
        self.geometry("640x710")
        self.resizable(False, False)
        self.configure(bg=self.COLOR_BG)

        # 字体
        self.FONT_NUM_BOLD = ("Consolas", 22, "bold")
        self.FONT_NUM = ("Consolas", 22)
        self.FONT_UI = ("Microsoft YaHei", 10)

        # 游戏状态
        self.sudoku = Sudoku()
        self.difficulty = "medium"
        self.selected_row = None
        self.selected_col = None
        self.hover_row = None
        self.hover_col = None
        self.history = []  # 撤销栈: [(row, col, old_value), ...]
        self.note_mode = False

        self._build_ui()
        self._bind_keys()
        self.new_game()

    # UI 构建
    def _build_ui(self):
        # ---- 顶部难度按钮 ----
        top_bar = tk.Frame(self, bg=self.COLOR_BG)
        top_bar.pack(pady=(15, 5))

        self._btn_easy = tk.Button(
            top_bar, text="⭐ 简单 Easy", font=self.FONT_UI,
            bg="#dbeafe", fg="#1e40af", activebackground="#bfdbfe",
            relief=tk.FLAT, padx=14, pady=4, cursor="hand2",
            command=lambda: self._set_difficulty("easy"))
        self._btn_easy.pack(side=tk.LEFT, padx=4)

        self._btn_medium = tk.Button(
            top_bar, text="⭐⭐ 中等 Medium", font=self.FONT_UI,
            bg="#dbeafe", fg="#1e40af", activebackground="#bfdbfe",
            relief=tk.FLAT, padx=14, pady=4, cursor="hand2",
            command=lambda: self._set_difficulty("medium"))
        self._btn_medium.pack(side=tk.LEFT, padx=4)

        self._btn_hard = tk.Button(
            top_bar, text="⭐⭐⭐ 困难 Hard", font=self.FONT_UI,
            bg="#dbeafe", fg="#1e40af", activebackground="#bfdbfe",
            relief=tk.FLAT, padx=14, pady=4, cursor="hand2",
            command=lambda: self._set_difficulty("hard"))
        self._btn_hard.pack(side=tk.LEFT, padx=4)

        # ---- 主体：棋盘 Canvas + 右侧数字面板 ----
        main_area = tk.Frame(self, bg=self.COLOR_BG)
        main_area.pack(pady=5, padx=5)

        # 棋盘 Canvas
        self.cell_size = 55
        self.margin = 5
        self.board_px = self.margin * 2 + self.cell_size * 9  # 505px
        self.canvas = tk.Canvas(
            main_area, width=self.board_px, height=self.board_px,
            bg=self.COLOR_BOARD_BG, highlightthickness=1,
            highlightbackground="#94a3b8", cursor="hand2")
        self.canvas.pack(side=tk.LEFT, padx=(0, 12))
        self.canvas.bind("<Button-1>", self._on_click)
        self.canvas.bind("<Motion>", self._on_motion)
        self.canvas.bind("<Leave>", self._on_leave)

        # 右侧数字面板
        num_panel = tk.Frame(main_area, bg=self.COLOR_BG)
        num_panel.pack(side=tk.LEFT, fill=tk.Y)

        tk.Label(num_panel, text="数字面板", font=self.FONT_UI,
                 bg=self.COLOR_BG, fg="#64748b").pack(pady=(0, 6))

        # 笔记模式切换按钮
        self._btn_note = tk.Button(
            num_panel, text="📝 笔记模式 OFF", font=self.FONT_UI,
            width=14, height=1, relief=tk.RAISED, bd=1,
            bg="#e2e8f0", fg="#334155",
            activebackground="#cbd5e1", cursor="hand2",
            command=self._toggle_note_mode)
        self._btn_note.pack(pady=(0, 8))

        grid_frame = tk.Frame(num_panel, bg=self.COLOR_BG)
        grid_frame.pack()

        self._num_btns = []
        for i in range(1, 10):
            btn = tk.Button(
                grid_frame, text=str(i),
                font=("Consolas", 18, "bold"),
                width=2, height=1, relief=tk.RAISED, bd=1,
                bg="#ffffff", fg="#2563eb",
                activebackground="#dbeafe", cursor="hand2",
                command=lambda n=i: self._input_number(n))
            r, c = (i - 1) // 3, (i - 1) % 3
            btn.grid(row=r, column=c, padx=2, pady=2)
            self._num_btns.append(btn)

        # 擦除按钮
        self._erase_btn = tk.Button(
            num_panel, text="✕ 擦除", font=self.FONT_UI,
            width=8, height=1, relief=tk.RAISED, bd=1,
            bg="#fef2f2", fg="#dc2626",
            activebackground="#fecaca", cursor="hand2",
            command=self._erase_cell)
        self._erase_btn.pack(pady=(10, 0))

        # ---- 底部操作按钮 ----
        btn_bar = tk.Frame(self, bg=self.COLOR_BG)
        btn_bar.pack(pady=(12, 5))

        self._btn_undo = tk.Button(
            btn_bar, text="↩ 撤销 Undo", font=self.FONT_UI,
            bg="#f1f5f9", fg="#334155", activebackground="#e2e8f0",
            relief=tk.FLAT, padx=14, pady=5, cursor="hand2",
            command=self.undo_action)
        self._btn_undo.pack(side=tk.LEFT, padx=4)

        self._btn_solve = tk.Button(
            btn_bar, text="💡 自动求解", font=self.FONT_UI,
            bg="#f1f5f9", fg="#334155", activebackground="#e2e8f0",
            relief=tk.FLAT, padx=14, pady=5, cursor="hand2",
            command=self._auto_solve)
        self._btn_solve.pack(side=tk.LEFT, padx=4)

        self._btn_new = tk.Button(
            btn_bar, text="🔄 新游戏", font=self.FONT_UI,
            bg="#3b82f6", fg="#ffffff", activebackground="#2563eb",
            relief=tk.FLAT, padx=14, pady=5, cursor="hand2",
            command=self.new_game)
        self._btn_new.pack(side=tk.LEFT, padx=4)

        # ---- 状态栏 ----
        self._status_text = tk.StringVar(value="就绪 Ready")
        tk.Label(self, textvariable=self._status_text, font=self.FONT_UI,
                 bg=self.COLOR_BG, fg="#64748b", anchor=tk.CENTER).pack(
            pady=(8, 2), fill=tk.X)

        self._progress_text = tk.StringVar(value="")
        tk.Label(self, textvariable=self._progress_text, font=self.FONT_UI,
                 bg=self.COLOR_BG, fg="#94a3b8").pack()

        # 初始更新难度按钮样式
        self._update_diff_highlight()

    # 键盘绑定
    def _bind_keys(self):
        self.bind("<Key>", self._on_key)

    def _on_key(self, event):
        """统一键盘事件处理"""
        # 方向键
        dir_map = {"Up": (-1, 0), "Down": (1, 0), "Left": (0, -1), "Right": (0, 1)}
        if event.keysym in dir_map:
            dr, dc = dir_map[event.keysym]
            self._move_selection(dr, dc)
            return

        # 数字键（主键盘 + 小键盘）
        if event.char and event.char.isdigit() and event.char != "0":
            self._input_number(int(event.char))
            return
        if event.keysym.startswith("KP_") and event.keysym[3:].isdigit():
            n = int(event.keysym[3:])
            if 1 <= n <= 9:
                self._input_number(n)
                return

        # 删除
        if event.keysym in ("BackSpace", "Delete"):
            self._erase_cell()
            return

        # Ctrl+Z 撤销
        if (event.keysym == "z" or event.keysym == "Z") and (
                event.state & 0x4):
            self.undo_action()
            return

    # 棋盘绘制
    def _draw_board(self):
        self.canvas.delete("all")
        cs = self.cell_size
        mg = self.margin
        conflicts = self.sudoku.get_conflicts()

        # ---- 绘制单元格背景 ----
        for r in range(9):
            for c in range(9):
                x1, y1 = mg + c * cs, mg + r * cs
                x2, y2 = x1 + cs, y1 + cs

                fill = None
                if self.selected_row is not None:
                    same_row = (r == self.selected_row)
                    same_col = (c == self.selected_col)
                    same_box = (r // 3 == self.selected_row // 3 and
                                c // 3 == self.selected_col // 3)

                    if r == self.selected_row and c == self.selected_col:
                        fill = self.COLOR_SELECTED
                    elif same_row or same_col or same_box:
                        fill = self.COLOR_RELATED

                if fill:
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2, fill=fill, outline="")

                # 悬停高亮（不覆盖选中格）
                if (r == self.hover_row and c == self.hover_col and
                        not (self.selected_row == r and self.selected_col == c)):
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2, fill=self.COLOR_HOVER, outline="")

        # ---- 选中格蓝色边框 ----
        if self.selected_row is not None:
            x1 = mg + self.selected_col * cs
            y1 = mg + self.selected_row * cs
            self.canvas.create_rectangle(
                x1, y1, x1 + cs, y1 + cs,
                outline=self.COLOR_HIGHLIGHT, width=3)

        # ---- 绘制数字 ----
        for r in range(9):
            for c in range(9):
                val = self.sudoku.board[r][c]
                if val == 0:
                    continue
                cx = mg + c * cs + cs // 2
                cy = mg + r * cs + cs // 2
                is_init = self.sudoku.is_initial(r, c)
                is_conf = (r, c) in conflicts
                if is_conf:
                    color = self.COLOR_CONFLICT
                elif is_init:
                    color = self.COLOR_INITIAL
                else:
                    color = self.COLOR_PLAYER
                font = self.FONT_NUM_BOLD if is_init else self.FONT_NUM
                self.canvas.create_text(
                    cx, cy, text=str(val), fill=color, font=font)

        # ---- 绘制候选数（小字九宫格排列） ----
        offsets = {
            1: (-12, -12), 2: (0, -12), 3: (12, -12),
            4: (-12, 0),   5: (0, 0),   6: (12, 0),
            7: (-12, 12),  8: (0, 12),  9: (12, 12),
        }
        for r in range(9):
            for c in range(9):
                if self.sudoku.board[r][c] != 0:
                    continue
                marks = self.sudoku.pencil_marks[r][c]
                if not marks:
                    continue
                cx = mg + c * cs + cs // 2
                cy = mg + r * cs + cs // 2
                for num in sorted(marks):
                    dx, dy = offsets[num]
                    self.canvas.create_text(
                        cx + dx, cy + dy, text=str(num),
                        fill="#6b7280", font=("Consolas", 10))

        # ---- 绘制网格线 ----
        board_end = mg + 9 * cs
        for i in range(10):
            is_thick = (i % 3 == 0)
            width = 3 if is_thick else 1
            color = self.COLOR_GRID_THICK if is_thick else self.COLOR_GRID_THIN

            y = mg + i * cs
            self.canvas.create_line(mg, y, board_end, y, width=width, fill=color)
            x = mg + i * cs
            self.canvas.create_line(x, mg, x, board_end, width=width, fill=color)

        # ---- 更新进度 ----
        filled = sum(1 for r in range(9) for c in range(9)
                     if self.sudoku.board[r][c] != 0)
        self._progress_text.set(f"已填入: {filled}/81")

    # 鼠标事件
    def _on_click(self, event):
        r, c = self._xy_to_cell(event.x, event.y)
        self.selected_row = r
        self.selected_col = c
        self._draw_board()

    def _on_motion(self, event):
        r, c = self._xy_to_cell(event.x, event.y)
        if r != self.hover_row or c != self.hover_col:
            self.hover_row = r
            self.hover_col = c
            self._draw_board()

    def _on_leave(self, _event):
        if self.hover_row is not None:
            self.hover_row = None
            self.hover_col = None
            self._draw_board()

    def _xy_to_cell(self, x, y):
        """将画布坐标转为 (row, col)，越界返回 None"""
        cs = self.cell_size
        mg = self.margin
        c = (x - mg) // cs
        r = (y - mg) // cs
        if 0 <= r < 9 and 0 <= c < 9:
            return (int(r), int(c))
        return (None, None)

    # 游戏操作
    def _move_selection(self, dr, dc):
        if self.selected_row is None:
            self.selected_row = 0
            self.selected_col = 0
        else:
            self.selected_row = (self.selected_row + dr) % 9
            self.selected_col = (self.selected_col + dc) % 9
        self._draw_board()

    def _input_number(self, num):
        """在选中格填入数字 或 切换候选数（取决于笔记模式）"""
        if self.selected_row is None:
            self._status_text.set("请先点击选择一个格子")
            return
        r, c = self.selected_row, self.selected_col
        if self.sudoku.is_initial(r, c):
            self._status_text.set("初始数字不可修改")
            return

        if self.note_mode:
            self.sudoku.toggle_pencil_mark(r, c, num)
            self._draw_board()
            return

        old = self.sudoku.board[r][c]
        if old == num:
            return
        self.sudoku.board[r][c] = num
        self.history.append((r, c, old))
        # 正式填入后清除当前格候选数，并清除相关格中该候选数
        self.sudoku.clear_pencil_marks(r, c)
        self.sudoku.auto_update_pencil_marks(r, c, num)
        self._draw_board()
        self._check_completion()

    def _toggle_note_mode(self):
        """切换笔记模式"""
        self.note_mode = not self.note_mode
        if self.note_mode:
            self._btn_note.configure(
                text="📝 笔记模式 ON", bg="#fbbf24", fg="#000000")
        else:
            self._btn_note.configure(
                text="📝 笔记模式 OFF", bg="#e2e8f0", fg="#334155")

    def _erase_cell(self):
        """擦除选中格"""
        if self.selected_row is None:
            return
        r, c = self.selected_row, self.selected_col
        if self.sudoku.is_initial(r, c):
            return
        old = self.sudoku.board[r][c]
        if old == 0:
            return
        self.sudoku.board[r][c] = 0
        self.history.append((r, c, old))
        self._draw_board()
        self._status_text.set(f"已清除 ({r + 1}, {c + 1})")

    def undo_action(self):
        """撤销上一步操作"""
        if not self.history:
            self._status_text.set("没有可撤销的操作")
            return
        r, c, old = self.history.pop()
        self.sudoku.board[r][c] = old
        self.selected_row = r
        self.selected_col = c
        self._draw_board()
        self._status_text.set(f"已撤销 ({r + 1}, {c + 1})")

    def _auto_solve(self):
        """回溯自动求解，显示毫秒耗时"""
        s = Sudoku()
        s.board = [row[:] for row in self.sudoku.initial_board]

        t0 = time.perf_counter()
        ok = s.solve()
        elapsed = (time.perf_counter() - t0) * 1000

        if ok:
            for r in range(9):
                for c in range(9):
                    if not self.sudoku.is_initial(r, c):
                        self.sudoku.board[r][c] = s.board[r][c]
            self.history.clear()
            self._draw_board()
            self._status_text.set(f"自动求解完成 | 耗时: {elapsed:.2f} ms")
        else:
            self._status_text.set("求解失败")

    def _check_completion(self):
        """检查是否完成（无空格且无冲突）"""
        if self.sudoku.is_complete() and not self.sudoku.get_conflicts():
            self._status_text.set("恭喜完成！")
            messagebox.showinfo("恭喜", "🎉 你成功完成了数独！")

    # 游戏流程
    def _set_difficulty(self, diff):
        if self.difficulty != diff:
            self.difficulty = diff
            self._update_diff_highlight()
            self.new_game()

    def _update_diff_highlight(self):
        """高亮当前难度按钮"""
        all_btns = {
            "easy": self._btn_easy,
            "medium": self._btn_medium,
            "hard": self._btn_hard,
        }
        labels = {
            "easy": "⭐ 简单 Easy",
            "medium": "⭐⭐ 中等 Medium",
            "hard": "⭐⭐⭐ 困难 Hard",
        }
        for diff, btn in all_btns.items():
            if diff == self.difficulty:
                btn.configure(text="● " + labels[diff], bg="#3b82f6", fg="#ffffff")
            else:
                btn.configure(text=labels[diff], bg="#dbeafe", fg="#1e40af")

    def new_game(self):
        """开始新游戏"""
        self._status_text.set("正在生成题目...")
        self.update_idletasks()  # 强制刷新 UI，避免生成耗时较长时界面卡死
        puzzle = SudokuGenerator.generate_puzzle(self.difficulty)
        self.sudoku.set_initial(puzzle)
        self.selected_row = None
        self.selected_col = None
        self.hover_row = None
        self.hover_col = None
        self.history.clear()
        self._draw_board()

        diff_names = {"easy": "简单 Easy", "medium": "中等 Medium", "hard": "困难 Hard"}
        clue_count = sum(1 for r in range(9) for c in range(9) if puzzle[r][c] != 0)
        self._status_text.set(f"新游戏 - {diff_names[self.difficulty]} | 提示数: {clue_count}")

# 入口
if __name__ == "__main__":
    random.seed()
    app = SudokuGame()
    app.mainloop()
