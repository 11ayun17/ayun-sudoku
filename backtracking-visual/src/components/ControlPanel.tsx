import { PlaybackSpeed } from "@/types";

interface ControlPanelProps {
  isPlaying: boolean;
  isComplete: boolean;
  speed: PlaybackSpeed;
  onPlay: () => void;
  onPause: () => void;
  onStepForward: () => void;
  onReset: () => void;
  onChangeSpeed: (speed: PlaybackSpeed) => void;
}

const SPEEDS: { value: PlaybackSpeed; label: string }[] = [
  { value: "slow", label: "慢速" },
  { value: "normal", label: "正常" },
  { value: "fast", label: "快速" },
];

export default function ControlPanel({
  isPlaying,
  isComplete,
  speed,
  onPlay,
  onPause,
  onStepForward,
  onReset,
  onChangeSpeed,
}: ControlPanelProps) {
  return (
    <div className="rounded-xl bg-white p-4 ring-1 ring-indigo-200 shadow-lg">
      <div className="flex items-center gap-3 mb-3">
        {isPlaying ? (
          <button
            onClick={onPause}
            className="px-4 py-2 rounded-lg bg-amber-50 text-amber-700
              hover:bg-amber-100 border border-amber-300
              transition-all duration-200 hover:scale-105 active:scale-95 font-medium"
          >
            暂停
          </button>
        ) : (
          <button
            onClick={onPlay}
            disabled={isComplete}
            className="px-4 py-2 rounded-lg bg-blue-500 text-white
              hover:bg-blue-600 border border-blue-500
              transition-all duration-200 hover:scale-105 active:scale-95 font-medium
              disabled:opacity-40 disabled:cursor-not-allowed disabled:hover:scale-100"
          >
            播放
          </button>
        )}

        <button
          onClick={onStepForward}
          disabled={isPlaying || isComplete}
          className="px-4 py-2 rounded-lg bg-indigo-50 text-indigo-700
            hover:bg-indigo-100 border border-indigo-200
            transition-all duration-200 hover:scale-105 active:scale-95 font-medium
            disabled:opacity-40 disabled:cursor-not-allowed disabled:hover:scale-100"
        >
          单步
        </button>

        <button
          onClick={onReset}
          className="px-4 py-2 rounded-lg bg-slate-50 text-slate-600
            hover:bg-slate-100 border border-slate-200
            transition-all duration-200 hover:scale-105 active:scale-95 font-medium"
        >
          重置
        </button>
      </div>

      <div className="flex items-center gap-2">
        <span className="text-xs text-slate-400 font-medium">速度:</span>
        {SPEEDS.map((s) => (
          <button
            key={s.value}
            onClick={() => onChangeSpeed(s.value)}
            className={`px-3 py-1 rounded-md text-xs font-medium transition-all duration-200
              ${
                speed === s.value
                  ? "bg-blue-500 text-white shadow-sm"
                  : "bg-slate-50 text-slate-500 border border-slate-200 hover:text-slate-700 hover:border-slate-300"
              }`}
          >
            {s.label}
          </button>
        ))}
      </div>
    </div>
  );
}