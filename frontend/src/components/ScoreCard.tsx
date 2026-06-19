import { ArrowDown, ArrowUp, Minus, type LucideIcon } from "lucide-react";
import GaugeChart from "./GaugeChart";
import type { ScoreInsight } from "../types";

type MetricType = "cmt" | "liked";

interface ScoreCardProps {
  title: string;
  insight: ScoreInsight;
  icon: LucideIcon;
  metricType: MetricType;
  accentClass?: string;
}

const TIER_BADGE: Record<ScoreInsight["tier"], string> = {
  good: "bg-emerald-100 text-emerald-800 ring-emerald-200",
  average: "bg-amber-100 text-amber-800 ring-amber-200",
  poor: "bg-red-100 text-red-700 ring-red-200",
};

function formatDelta(value: number, metricType: MetricType): string {
  const sign = value > 0 ? "+" : "";
  const unit = metricType === "cmt" ? "bình luận" : "lượt thích";
  return `${sign}${Math.round(value)} ${unit}`;
}

function DeltaBadge({
  value,
  metricType,
  kind,
}: {
  value: number;
  metricType: MetricType;
  kind: "engagement" | "score";
}) {
  const isUp = value > 0;
  const isFlat = value === 0;
  const Icon = isFlat ? Minus : isUp ? ArrowUp : ArrowDown;
  const colorClass = isFlat
    ? "text-sage-500"
    : isUp
      ? "text-emerald-600"
      : "text-red-600";

  const text =
    kind === "score"
      ? `${value > 0 ? "+" : ""}${value.toFixed(4)} điểm`
      : formatDelta(value, metricType);

  return (
    <span className={`inline-flex items-center gap-1 text-xs font-medium ${colorClass}`}>
      <Icon className="h-3.5 w-3.5" />
      {text}
      <span className="font-normal text-sage-400">
        {kind === "score" ? "so với lần trước" : "so với event trước"}
      </span>
    </span>
  );
}

export default function ScoreCard({
  title,
  insight,
  icon: Icon,
  metricType,
  accentClass = "text-sage-600",
}: ScoreCardProps) {
  return (
    <div className="card border-sage-200 bg-sage-50/80">
      <div className="flex items-start justify-between gap-2">
        <div className="flex items-center gap-3">
          <Icon className={`h-5 w-5 shrink-0 ${accentClass}`} />
          <span className="text-sm font-medium text-sage-600">{title}</span>
        </div>
        <span
          className={`shrink-0 rounded-full px-2.5 py-0.5 text-xs font-semibold ring-1 ${TIER_BADGE[insight.tier]}`}
        >
          {insight.tier_label}
        </span>
      </div>

      <div className="mt-4 grid gap-4 sm:grid-cols-[1fr_auto] sm:items-center">
        <div>
          <div className="flex flex-wrap items-end gap-2">
            <p className="text-3xl font-bold tabular-nums text-sage-800">
              Top {insight.top_percent}%
            </p>
            <p className="mb-1 text-sm text-sage-500">
              Hạng {insight.rank}/10
            </p>
          </div>

          <p className="mt-1 text-xs text-sage-400" title="Giá trị gốc từ model AI">
            Score: {insight.score.toFixed(4)} · Bách phân vị: {insight.percentile}%
          </p>

          <p className="mt-3 text-sm leading-relaxed text-sage-700">{insight.description}</p>

          <div className="mt-3 flex flex-col gap-1">
            {insight.score_delta != null && (
              <DeltaBadge value={insight.score_delta} metricType={metricType} kind="score" />
            )}
            {insight.delta_engagement != null && insight.delta_engagement !== 0 && (
              <DeltaBadge
                value={insight.delta_engagement}
                metricType={metricType}
                kind="engagement"
              />
            )}
          </div>
        </div>

        <GaugeChart
          percentile={insight.percentile}
          tier={insight.tier}
          label={`${Math.round(insight.percentile)}%`}
        />
      </div>
    </div>
  );
}
