const ITEMS = [
  { color: "bg-indigo-100", border: "border-indigo-300", label: "初始给定" },
  { color: "bg-blue-300", border: "border-blue-400", label: "正在尝试" },
  { color: "bg-cyan-100", border: "border-cyan-300", label: "已填入" },
  { color: "bg-rose-200", border: "border-rose-300", label: "回溯撤销" },
];

export default function Legend() {
  return (
    <div className="flex items-center gap-5 flex-wrap justify-center">
      {ITEMS.map((item) => (
        <div key={item.label} className="flex items-center gap-2">
          <div
            className={`w-5 h-5 rounded border ${item.color} ${item.border}`}
          />
          <span className="text-xs text-slate-500">{item.label}</span>
        </div>
      ))}
    </div>
  );
}