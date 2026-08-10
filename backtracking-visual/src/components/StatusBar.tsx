interface StatusBarProps {
  stepCount: number;
  statusText: string;
  tryCount: number;
  backtrackCount: number;
  isComplete: boolean;
}

export default function StatusBar({
  stepCount,
  statusText,
  tryCount,
  backtrackCount,
  isComplete,
}: StatusBarProps) {
  return (
    <div className="rounded-xl bg-white p-4 ring-1 ring-indigo-200 shadow-lg">
      <div
        className={`text-sm font-medium mb-3 ${
          isComplete ? "text-emerald-600" : "text-blue-600"
        }`}
      >
        {statusText}
      </div>
      <div className="grid grid-cols-3 gap-3">
        <div className="text-center">
          <div className="text-2xl font-bold text-slate-800 font-mono">
            {stepCount}
          </div>
          <div className="text-xs text-slate-400 mt-1">步骤数</div>
        </div>
        <div className="text-center">
          <div className="text-2xl font-bold text-blue-600 font-mono">
            {tryCount}
          </div>
          <div className="text-xs text-slate-400 mt-1">尝试填入</div>
        </div>
        <div className="text-center">
          <div className="text-2xl font-bold text-rose-500 font-mono">
            {backtrackCount}
          </div>
          <div className="text-xs text-slate-400 mt-1">回溯次数</div>
        </div>
      </div>
    </div>
  );
}