import { useBacktrackingSolver } from "@/hooks/useBacktrackingSolver";
import Board from "@/components/Board";
import ControlPanel from "@/components/ControlPanel";
import StatusBar from "@/components/StatusBar";
import Legend from "@/components/Legend";

export default function Home() {
  const {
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
  } = useBacktrackingSolver();

  return (
    <div className="min-h-screen bg-gradient-to-b from-indigo-50 via-blue-50 to-sky-50 flex flex-col items-center justify-center p-4 sm:p-8">
      <h1 className="text-2xl sm:text-3xl font-bold mb-1 bg-gradient-to-r from-blue-600 to-indigo-600 bg-clip-text text-transparent">
        回溯算法可视化
      </h1>
      <p className="text-slate-400 text-sm mb-6">
        9×9 数独求解过程逐步演示
      </p>

      <div className="flex flex-col lg:flex-row items-start gap-6">
        <Board boardData={boardData} />

        <div className="flex flex-col gap-3 w-56">
          <ControlPanel
            isPlaying={isPlaying}
            isComplete={isComplete}
            speed={speed}
            onPlay={play}
            onPause={pause}
            onStepForward={stepForward}
            onReset={reset}
            onChangeSpeed={changeSpeed}
          />
          <StatusBar
            stepCount={stepCount}
            statusText={statusText}
            tryCount={tryCount}
            backtrackCount={backtrackCount}
            isComplete={isComplete}
          />
        </div>
      </div>

      <div className="mt-5">
        <Legend />
      </div>

      <p className="mt-6 text-xs text-slate-400 max-w-md text-center leading-relaxed">
        回溯算法通过"尝试 → 递归 → 失败 → 回溯"的方式搜索解空间。蓝色表示正在尝试填入，青色表示确认填入，红色表示冲突后回溯撤销。
      </p>
    </div>
  );
}