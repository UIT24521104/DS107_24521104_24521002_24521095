interface GaugeChartProps {
  percentile: number;
  tier: "poor" | "average" | "good";
  label?: string;
}

const TIER_COLORS = {
  poor: "#ef4444",
  average: "#f59e0b",
  good: "#10b981",
} as const;

export default function GaugeChart({ percentile, tier, label }: GaugeChartProps) {
  const clamped = Math.min(100, Math.max(0, percentile));
  const angle = 180 + (clamped / 100) * 180;
  const needleRad = (angle * Math.PI) / 180;
  const needleX = 100 + 58 * Math.cos(needleRad);
  const needleY = 100 + 58 * Math.sin(needleRad);

  return (
    <div className="flex flex-col items-center">
      <svg viewBox="0 0 200 120" className="h-28 w-full max-w-[220px]" aria-hidden>
        <path
          d="M 30 100 A 70 70 0 0 1 170 100"
          fill="none"
          stroke="#fecaca"
          strokeWidth="14"
          strokeLinecap="round"
        />
        <path
          d="M 30 100 A 70 70 0 0 1 100 30"
          fill="none"
          stroke="#fde68a"
          strokeWidth="14"
          strokeLinecap="round"
        />
        <path
          d="M 100 30 A 70 70 0 0 1 170 100"
          fill="none"
          stroke="#a7f3d0"
          strokeWidth="14"
          strokeLinecap="round"
        />
        <line
          x1="100"
          y1="100"
          x2={needleX}
          y2={needleY}
          stroke={TIER_COLORS[tier]}
          strokeWidth="3"
          strokeLinecap="round"
        />
        <circle cx="100" cy="100" r="6" fill={TIER_COLORS[tier]} />
        <text x="24" y="112" fontSize="8" fill="#9ca3af">
          0%
        </text>
        <text x="92" y="18" fontSize="8" fill="#9ca3af">
          50%
        </text>
        <text x="168" y="112" fontSize="8" fill="#9ca3af">
          100%
        </text>
      </svg>
      {label && (
        <p className="-mt-1 text-center text-xs font-semibold text-sage-600">{label}</p>
      )}
      <div className="mt-1 flex gap-3 text-[10px] text-sage-400">
        <span className="flex items-center gap-1">
          <span className="inline-block h-2 w-2 rounded-full bg-red-400" />
          Thấp
        </span>
        <span className="flex items-center gap-1">
          <span className="inline-block h-2 w-2 rounded-full bg-amber-400" />
          TB
        </span>
        <span className="flex items-center gap-1">
          <span className="inline-block h-2 w-2 rounded-full bg-emerald-400" />
          Cao
        </span>
      </div>
    </div>
  );
}
