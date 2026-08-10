import { useState, useRef, useCallback, useEffect } from "react";
import { CellData, CellStatus, Step, PlaybackSpeed, SPEED_MAP } from "@/types";
import { DEMO_PUZZLE, SudokuSolver } from "@/lib/solver";

function createBoardData(
  board: number[][],
  initial: number[][],
  highlight: { row: number; col: number; status: CellStatus } | null
): CellData[][] {
  return board.map((row, r) =>
    row.map((val, c) => {
      const isHighlight =
        highlight && highlight.row === r && highlight.col === c;
      return {
        row: r,
        col: c,
        value: val,
        status: initial[r][c] !== 0
          ? "initial"
          : isHighlight
          ? highlight!.status
          : val !== 0
          ? "confirmed"
          : "empty",
      };
    })
  );
}

export function useBacktrackingSolver() {
  const [boardData, setBoardData] = useState<CellData[][]>(() =>
    createBoardData(DEMO_PUZZLE, DEMO_PUZZLE, null)
  );
  const [isPlaying, setIsPlaying] = useState(false);
  const [isComplete, setIsComplete] = useState(false);
  const [speed, setSpeed] = useState<PlaybackSpeed>("normal");
  const [stepCount, setStepCount] = useState(0);
  const [statusText, setStatusText] = useState("准备就绪");
  const [tryCount, setTryCount] = useState(0);
  const [backtrackCount, setBacktrackCount] = useState(0);

  const stepsRef = useRef<Step[]>([]);
  const stepIndexRef = useRef(0);
  const timerRef = useRef<number | null>(null);
  const boardRef = useRef(DEMO_PUZZLE.map((r) => [...r]));
  const initialRef = useRef(DEMO_PUZZLE.map((r) => [...r]));

  const collectSteps = useCallback(() => {
    const solver = new SudokuSolver(DEMO_PUZZLE.map((r) => [...r]));
    const steps: Step[] = [];
    for (const step of solver.solve()) {
      steps.push(step);
    }
    return steps;
  }, []);

  const reset = useCallback(() => {
    if (timerRef.current) {
      clearTimeout(timerRef.current);
      timerRef.current = null;
    }
    boardRef.current = DEMO_PUZZLE.map((r) => [...r]);
    initialRef.current = DEMO_PUZZLE.map((r) => [...r]);
    setIsPlaying(false);
    setIsComplete(false);
    setStepCount(0);
    setTryCount(0);
    setBacktrackCount(0);
    setStatusText("准备就绪");
    stepIndexRef.current = 0;
    stepsRef.current = [];
    setBoardData(createBoardData(DEMO_PUZZLE, DEMO_PUZZLE, null));
  }, []);

  const applyStep = useCallback((step: Step) => {
    if (step.type === "try") {
      boardRef.current[step.row][step.col] = step.value;
      setBoardData(
        createBoardData(
          boardRef.current.map((r) => [...r]),
          initialRef.current,
          { row: step.row, col: step.col, status: "trying" }
        )
      );
      setTryCount((c) => c + 1);
      setStatusText(`尝试在 (${step.row + 1},${step.col + 1}) 填入 ${step.value}`);
    } else if (step.type === "confirm") {
      setBoardData(
        createBoardData(
          boardRef.current.map((r) => [...r]),
          initialRef.current,
          { row: step.row, col: step.col, status: "confirmed" }
        )
      );
    } else if (step.type === "backtrack") {
      boardRef.current[step.row][step.col] = 0;
      setBoardData(
        createBoardData(
          boardRef.current.map((r) => [...r]),
          initialRef.current,
          { row: step.row, col: step.col, status: "backtracking" }
        )
      );
      setBacktrackCount((c) => c + 1);
      setStatusText(`回溯：撤销 (${step.row + 1},${step.col + 1}) 的 ${step.value}`);
    } else if (step.type === "complete") {
      setIsComplete(true);
      setIsPlaying(false);
      setStatusText("求解完成！");
    }
    setStepCount(step.stepNumber);
  }, []);

  const stepForward = useCallback(() => {
    if (isComplete) return;
    if (stepsRef.current.length === 0) {
      stepsRef.current = collectSteps();
    }
    if (stepIndexRef.current < stepsRef.current.length) {
      const step = stepsRef.current[stepIndexRef.current];
      stepIndexRef.current++;
      applyStep(step);
      return true;
    }
    return false;
  }, [isComplete, collectSteps, applyStep]);

  const play = useCallback(() => {
    if (isComplete) return;
    setIsPlaying(true);
    if (stepsRef.current.length === 0) {
      stepsRef.current = collectSteps();
    }

    const runStep = () => {
      if (stepIndexRef.current >= stepsRef.current.length) {
        setIsPlaying(false);
        return;
      }
      const step = stepsRef.current[stepIndexRef.current];
      stepIndexRef.current++;
      applyStep(step);

      if (step.type === "complete") {
        setIsPlaying(false);
        return;
      }

      timerRef.current = window.setTimeout(runStep, SPEED_MAP[speed]);
    };

    runStep();
  }, [isComplete, collectSteps, applyStep, speed]);

  const pause = useCallback(() => {
    setIsPlaying(false);
    if (timerRef.current) {
      clearTimeout(timerRef.current);
      timerRef.current = null;
    }
  }, []);

  const changeSpeed = useCallback((s: PlaybackSpeed) => {
    setSpeed(s);
  }, []);

  useEffect(() => {
    return () => {
      if (timerRef.current) clearTimeout(timerRef.current);
    };
  }, []);

  return {
    boardData,
    isPlaying,
    isComplete,
    speed,
    stepCount,
    statusText,
    tryCount,
    backtrackCount,
    play,
    pause,
    stepForward,
    reset,
    changeSpeed,
  };
}