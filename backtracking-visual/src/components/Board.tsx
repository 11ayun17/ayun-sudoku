import { CellData } from "@/types";
import Cell from "./Cell";

interface BoardProps {
  boardData: CellData[][];
}

export default function Board({ boardData }: BoardProps) {
  return (
    <div className="inline-block rounded-xl bg-white p-3 shadow-xl ring-1 ring-indigo-200">
      <div className="grid grid-cols-9 border-2 border-indigo-400 rounded-lg overflow-hidden">
        {boardData.flat().map((cell) => {
          const isRightBorder = (cell.col + 1) % 3 === 0 && cell.col !== 8;
          const isBottomBorder = (cell.row + 1) % 3 === 0 && cell.row !== 8;
          return (
            <div
              key={`${cell.row}-${cell.col}`}
              className={`
                ${isRightBorder ? "border-r-[2.5px] border-r-indigo-400" : "border-r border-indigo-100"}
                ${isBottomBorder ? "border-b-[2.5px] border-b-indigo-400" : "border-b border-indigo-100"}
              `}
            >
              <Cell cell={cell} />
            </div>
          );
        })}
      </div>
    </div>
  );
}