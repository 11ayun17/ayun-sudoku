import { Step } from "@/types";

export class SudokuSolver {
  private board: number[][];
  private stepCount: number;
  private initialBoard: number[][];

  constructor(puzzle: number[][]) {
    this.board = puzzle.map((r) => [...r]);
    this.initialBoard = puzzle.map((r) => [...r]);
    this.stepCount = 0;
  }

  *solve(): Generator<Step, boolean, undefined> {
    const empty = this.findEmpty();
    if (!empty) {
      this.stepCount++;
      yield {
        type: "complete",
        row: -1,
        col: -1,
        value: 0,
        stepNumber: this.stepCount,
      };
      return true;
    }

    const [row, col] = empty;
    for (let num = 1; num <= 9; num++) {
      this.stepCount++;
      yield {
        type: "try",
        row,
        col,
        value: num,
        stepNumber: this.stepCount,
      };

      if (this.isValid(row, col, num)) {
        this.board[row][col] = num;
        this.stepCount++;
        yield {
          type: "confirm",
          row,
          col,
          value: num,
          stepNumber: this.stepCount,
        };

        const gen = this.solve();
        let result = gen.next();
        while (!result.done) {
          yield result.value as Step;
          result = gen.next();
        }

        if (result.value) {
          return true;
        }

        this.board[row][col] = 0;
        this.stepCount++;
        yield {
          type: "backtrack",
          row,
          col,
          value: num,
          stepNumber: this.stepCount,
        };
      }
    }

    return false;
  }

  private findEmpty(): [number, number] | null {
    for (let r = 0; r < 9; r++) {
      for (let c = 0; c < 9; c++) {
        if (this.board[r][c] === 0) return [r, c];
      }
    }
    return null;
  }

  private isValid(row: number, col: number, num: number): boolean {
    for (let c = 0; c < 9; c++) {
      if (this.board[row][c] === num) return false;
    }
    for (let r = 0; r < 9; r++) {
      if (this.board[r][col] === num) return false;
    }
    const br = Math.floor(row / 3) * 3;
    const bc = Math.floor(col / 3) * 3;
    for (let r = br; r < br + 3; r++) {
      for (let c = bc; c < bc + 3; c++) {
        if (this.board[r][c] === num) return false;
      }
    }
    return true;
  }
}

export const DEMO_PUZZLE = [
  [5, 3, 0, 0, 7, 0, 0, 0, 0],
  [6, 0, 0, 1, 9, 5, 0, 0, 0],
  [0, 9, 8, 0, 0, 0, 0, 6, 0],
  [8, 0, 0, 0, 6, 0, 0, 0, 3],
  [4, 0, 0, 8, 0, 3, 0, 0, 1],
  [7, 0, 0, 0, 2, 0, 0, 0, 6],
  [0, 6, 0, 0, 0, 0, 2, 8, 0],
  [0, 0, 0, 4, 1, 9, 0, 0, 5],
  [0, 0, 0, 0, 8, 0, 0, 7, 9],
];