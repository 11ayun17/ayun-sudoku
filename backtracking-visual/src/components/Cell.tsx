import { CellData } from "@/types";

interface CellProps {
  cell: CellData;
}

const STATUS_STYLES: Record<string, string> = {
  initial: "bg-indigo-50 text-indigo-900",
  trying:
    "bg-blue-300 text-blue-900 animate-[pulse_0.15s_ease-in-out]",
  confirmed:
    "bg-cyan-100 text-cyan-900 transition-colors duration-300",
  backtracking:
    "bg-rose-200 text-rose-900 animate-[shake_0.3s_ease-in-out]",
  empty: "bg-white text-slate-300",
};

export default function Cell({ cell }: CellProps) {
  const { value, status } = cell;

  return (
    <div
      className={`w-9 h-9 sm:w-11 sm:h-11 flex items-center justify-center
        font-mono font-bold select-none text-base sm:text-lg
        ${STATUS_STYLES[status]}`}
    >
      {value !== 0 ? value : ""}
    </div>
  );
}