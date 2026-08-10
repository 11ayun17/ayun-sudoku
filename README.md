# ayun-sudoku

> Python 课程实训综合数独项目 —— 三套 Python 终端/桌面程序 + 一套回溯算法可视化网页

## 📋 项目功能总览

本项目围绕**数独游戏**实现了 4 套独立程序，覆盖控制台交互、图形桌面界面、前端算法可视化三大方向：

| 序号 | 文件/目录 | 类型 | 说明 |
|------|-----------|------|------|
| 1 | `shuduchu.py` | Python 控制台 | 初代基础单人终端数独 |
| 2 | `shudushuang.py` | Python 控制台 | 进阶版控制台数独（候选数标记 + 可视化） |
| 3 | `shudutanchuang.py` | Python GUI | Tkinter 图形桌面弹窗版数独 |
| 4 | `backtracking-visual/` | 前端网页 | 回溯算法可视化（Vite + React + TS） |

---

## 📁 项目目录结构

```
ayun-sudoku/
├── README.md                    # 项目总介绍
├── .gitignore                   # 全局过滤配置
├── requirements.txt             # Python 依赖清单
├── shuduchu.py                  # 基础单人控制台数独
├── shudushuang.py              # 增强版控制台数独
├── shudutanchuang.py           # Tkinter 图形桌面弹窗版数独
└── backtracking-visual/        # 回溯算法可视化网页
    ├── public/
    ├── src/
    │   ├── components/         # React 组件（Board, Cell, ControlPanel 等）
    │   ├── hooks/              # 回溯求解器 Hook
    │   ├── lib/                # 求解算法核心
    │   ├── pages/              # 页面组件
    │   └── types/              # TypeScript 类型定义
    ├── index.html
    ├── package.json
    ├── vite.config.ts
    └── tailwind.config.js
```

---

## 🐍 三套 Python 数独程序

### 1. shuduchu.py —— 初代基础单人终端数独

基础控制台数独游戏，适合快速体验数独玩法。

**核心功能：**
- 支持简单 / 中等 / 困难三种难度随机生成
- 棋盘彩色显示（青色 = 初始给定，绿色 = 玩家填入）
- 输入 `行 列 数字` 填入，输入 `0` 清空格子
- `u` 撤销上一步操作
- `s` 一键自动求解（回溯算法 + 计时）
- 仅有普通棋盘显示，**无候选数功能**

**启动命令：**

```bash
python shuduchu.py
```

---

### 2. shudushuang.py —— 进阶版控制台数独

在基础版之上新增**候选数手动标记**与**候选数分栏可视化显示**，适合数独推理练习。

**核心功能：**
- 继承基础版全部功能（三难度、填数、撤销、求解）
- `c 行 列 数字` —— 手动添加 / 移除指定格子的候选数
- `v` 键 —— 在普通模式和候选数分栏显示模式之间切换
- 候选数模式以九宫格小数字展示每个空格已标记的候选数
- 已填入数字的格子不可设置候选数

**启动命令：**

```bash
python shudushuang.py
```

---

### 3. shudutanchuang.py —— Tkinter 图形桌面弹窗版数独

可视化 GUI 数独，体验最完整的交互功能。

**核心功能：**
- 🖱️ 图形化界面，鼠标点击选格，右侧数字面板快速输入
- 📝 笔记模式（铅笔候选数）—— 九宫格小字显示，直观清晰
- 🎨 同行 / 同列 / 同宫浅蓝高亮，选中格深蓝边框
- 🔴 冲突数字自动标红
- ⌨️ 全键盘支持：方向键移动选格、数字键填入、Backspace/Delete 擦除、Ctrl+Z 撤销
- ↩ 撤销上一步操作
- 💡 一键自动求解（回溯算法，显示毫秒耗时）
- ⭐ 简单 / 中等 / 困难三种难度一键切换
- 📊 实时统计已填入格子数量

**启动命令：**

```bash
python shudutanchuang.py
```

> 注意：Tkinter 为 Python 标准库自带，无需额外安装。Linux 用户若提示缺少 tkinter，请通过系统包管理器安装 `python3-tk`。

---

## 🌐 回溯算法网页可视化 —— backtracking-visual

独立前端项目，使用 **Vite + React + TypeScript + TailwindCSS** 开发，动态演示数独回溯算法的完整解题过程。

直观展示：
- 🔍 递归搜索顺序
- ✏️ 填数尝试
- ↩ 失败回退（回溯）
- 🎯 最终完成

**启动教程：**

```bash
# 1. 进入前端项目目录
cd backtracking-visual

# 2. 安装依赖（首次运行需要）
npm install

# 3. 启动开发服务器
npm run dev

# 4. 浏览器打开终端输出的地址（通常是 http://localhost:5173）
```

其他可用命令：

```bash
npm run build     # 生产构建
npm run preview   # 预览构建产物
npm run lint      # 代码检查
```

---

## 🛠 技术栈说明

| 层次 | 技术 |
|------|------|
| Python 控制台 | Python 3.x，标准库（`random`, `time`） |
| Python GUI | Python 3.x，Tkinter（标准库自带） |
| 前端框架 | React 18 + TypeScript |
| 构建工具 | Vite 6 |
| 样式方案 | TailwindCSS 3 |
| 算法核心 | 回溯搜索（Backtracking） |

---

## 📌 项目说明

- 本项目为 **Python 课程实训作业**，仅供学习参考使用
- 所有 Python 程序仅使用内置标准库，无需 `pip install` 任何第三方包
- 前端网页项目需 Node.js 环境运行
- 三套 Python 程序均包含完整的数独核心算法：棋盘验证、回溯求解、唯一解检测、随机谜题生成
