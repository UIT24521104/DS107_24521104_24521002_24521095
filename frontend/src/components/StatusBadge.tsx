import { Activity, CheckCircle2, XCircle } from "lucide-react";
import type { HealthResponse } from "../types";

interface StatusBadgeProps {
  health: HealthResponse | null;
  loading: boolean;
}

export default function StatusBadge({ health, loading }: StatusBadgeProps) {
  if (loading) {
    return (
      <span className="inline-flex items-center gap-2 rounded-full bg-sage-100 px-4 py-2 text-sm text-sage-600">
        <Activity className="h-4 w-4 animate-pulse" />
        Đang kiểm tra backend...
      </span>
    );
  }

  if (!health?.model_loaded) {
    return (
      <span className="inline-flex items-center gap-2 rounded-full bg-red-100 px-4 py-2 text-sm font-medium text-red-700">
        <XCircle className="h-4 w-4" />
        Model chưa load
      </span>
    );
  }

  return (
    <span className="inline-flex items-center gap-2 rounded-full bg-sage-100 px-4 py-2 text-sm font-medium text-sage-700">
      <CheckCircle2 className="h-4 w-4 text-sage-600" />
      {health.model_type} · {health.n_features} features · v{health.version}
    </span>
  );
}
