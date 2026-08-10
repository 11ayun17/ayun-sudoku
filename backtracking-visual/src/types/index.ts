export type CellStatus = "initial" | "trying" | "confirmed" | "backtracking" | "empty";

export interface CellData {
  row: number;
  col: number;
  value: number;
  status: CellStatus;
}

export interface Step {
  type: "try" | "confirm" | "backtrack" | "complete";
  row: number;
  col: number;
  value: number;
  stepNumber: number;
}

export type PlaybackSpeed = "slow" | "normal" | "fast";

export const SPEED_MAP: Record<PlaybackSpeed, number> = {
  slow: 300,
  normal: 100,
  fast: 15,
};