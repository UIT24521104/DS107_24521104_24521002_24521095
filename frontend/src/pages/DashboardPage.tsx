import { useCallback, useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  LineChart,
  Line,
  Legend,
} from "recharts";
import {
  Heart,
  MessageCircle,
  Package,
  RefreshCw,
  Sparkles,
  TrendingUp,
} from "lucide-react";
import { api, formatNumber, formatPrice } from "../api/client";
import ScoreCard from "../components/ScoreCard";
import type {
  AnalyzeResponse,
  DashboardResponse,
  PredictionScores,
} from "../types";

const defaultEvent = {
  timestamp: new Date().toISOString().split("T")[0],
  historical_sold: 100,
  liked_count: 50,
  cmt_count: 10,
  stock: 200,
  rating_star: 4.5,
  rating_count: 80,
  one_rating: 2,
  two_rating: 3,
  three_rating: 5,
  four_rating: 20,
  five_rating: 60,
};

export default function DashboardPage() {
  const { id } = useParams<{ id: string }>();
  const productId = Number(id);

  const [dashboard, setDashboard] = useState<DashboardResponse | null>(null);
  const [prediction, setPrediction] = useState<PredictionScores | null>(null);
  const [loading, setLoading] = useState(true);
  const [actionLoading, setActionLoading] = useState(false);
  const [error, setError] = useState("");
  const [eventForm, setEventForm] = useState(defaultEvent);
  const [showEventForm, setShowEventForm] = useState(false);

  const loadDashboard = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      const data = await api.getDashboard(productId);
      setDashboard(data);
    } catch {
      setError("Không thể tải dashboard. Kiểm tra backend đang chạy.");
    } finally {
      setLoading(false);
    }
  }, [productId]);

  useEffect(() => {
    loadDashboard();
  }, [loadDashboard]);

  const handlePredict = async () => {
    setActionLoading(true);
    setError("");
    try {
      const scores = await api.predict(productId);
      setPrediction(scores);
    } catch (err: unknown) {
      const msg =
        err && typeof err === "object" && "response" in err
          ? (err as { response?: { data?: { detail?: string } } }).response?.data?.detail
          : "Predict thất bại";
      setError(String(msg ?? "Lỗi"));
    } finally {
      setActionLoading(false);
    }
  };

  const handleAnalyze = async () => {
    setActionLoading(true);
    setError("");
    try {
      const data: AnalyzeResponse = await api.analyze(productId);
      setDashboard({
        product: data.product,
        summary: data.summary,
        history: data.history,
      });
      setPrediction(data.prediction);
    } catch (err: unknown) {
      const msg =
        err && typeof err === "object" && "response" in err
          ? (err as { response?: { data?: { detail?: string } } }).response?.data?.detail
          : "Analyze thất bại";
      setError(String(msg ?? "Lỗi"));
    } finally {
      setActionLoading(false);
    }
  };

  const handleAddEvent = async (e: React.FormEvent) => {
    e.preventDefault();
    setActionLoading(true);
    setError("");
    try {
      const result = await api.createEvent({
        product_id: productId,
        ...eventForm,
        historical_sold: Number(eventForm.historical_sold),
        liked_count: Number(eventForm.liked_count),
        cmt_count: Number(eventForm.cmt_count),
        stock: Number(eventForm.stock),
        rating_star: Number(eventForm.rating_star),
        rating_count: Number(eventForm.rating_count),
        one_rating: Number(eventForm.one_rating),
        two_rating: Number(eventForm.two_rating),
        three_rating: Number(eventForm.three_rating),
        four_rating: Number(eventForm.four_rating),
        five_rating: Number(eventForm.five_rating),
      });
      setPrediction(result.prediction);
      setShowEventForm(false);
      await loadDashboard();
    } catch (err: unknown) {
      const msg =
        err && typeof err === "object" && "response" in err
          ? (err as { response?: { data?: { detail?: string } } }).response?.data?.detail
          : "Thêm event thất bại";
      setError(String(msg ?? "Lỗi"));
    } finally {
      setActionLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex min-h-[50vh] items-center justify-center text-sage-500">
        Đang tải dashboard...
      </div>
    );
  }

  if (!dashboard) {
    return (
      <div className="mx-auto max-w-6xl px-4 py-16 text-center sm:px-6">
        <p className="text-red-600">{error || "Không tìm thấy sản phẩm"}</p>
      </div>
    );
  }

  const { product, summary, history } = dashboard;
  const chartData = history.map((h) => ({
    date: h.timestamp,
    sold: h.historical_sold,
    liked: h.liked_count,
    cmt: h.cmt_count,
    stock: h.stock,
  }));

  return (
    <div className="mx-auto max-w-6xl px-4 py-8 sm:px-6">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between">
        <div>
          <p className="text-sm font-medium text-sage-500">Dashboard · #{product.product_id}</p>
          <h1 className="mt-1 text-2xl font-bold text-sage-800 sm:text-3xl">{product.name}</h1>
          <p className="mt-2 text-xl font-bold text-shopee-orange">
            {formatPrice(product.price)}
          </p>
        </div>
        <div className="flex flex-wrap gap-3">
          <button
            type="button"
            onClick={handlePredict}
            disabled={actionLoading || history.length === 0}
            className="btn-secondary !rounded-xl"
          >
            <Sparkles className="h-4 w-4" />
            Predict
          </button>
          <button
            type="button"
            onClick={handleAnalyze}
            disabled={actionLoading || history.length === 0}
            className="btn-primary !rounded-xl"
          >
            <TrendingUp className="h-4 w-4" />
            Analyze
          </button>
          <button
            type="button"
            onClick={() => setShowEventForm(!showEventForm)}
            className="btn-primary !rounded-xl bg-shopee-orange hover:bg-orange-600"
          >
            + Thêm Event
          </button>
          <button
            type="button"
            onClick={loadDashboard}
            className="rounded-xl border border-sage-200 p-3 text-sage-600 hover:bg-sage-50"
            aria-label="Refresh"
          >
            <RefreshCw className="h-4 w-4" />
          </button>
        </div>
      </div>

      {error && (
        <p className="mt-4 rounded-xl bg-red-50 px-4 py-3 text-sm text-red-700">{error}</p>
      )}

      <div className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <div className="card">
          <div className="flex items-center gap-3">
            <Package className="h-5 w-5 text-sage-500" />
            <span className="text-sm text-sage-500">Đã bán</span>
          </div>
          <p className="mt-2 text-2xl font-bold text-sage-800">
            {formatNumber(summary.current_sold)}
          </p>
        </div>
        <div className="card">
          <div className="flex items-center gap-3">
            <Package className="h-5 w-5 text-sage-500" />
            <span className="text-sm text-sage-500">Tồn kho</span>
          </div>
          <p className="mt-2 text-2xl font-bold text-sage-800">
            {formatNumber(summary.current_stock)}
          </p>
        </div>
        <div className="card">
          <div className="flex items-center gap-3">
            <TrendingUp className="h-5 w-5 text-sage-500" />
            <span className="text-sm text-sage-500">Obs rank</span>
          </div>
          <p className="mt-2 text-2xl font-bold text-sage-800">{summary.obs_rank}</p>
        </div>
      </div>

      {prediction && (
        <div className="mt-4 grid gap-4 lg:grid-cols-2">
          <ScoreCard
            title="Score CMT (AI)"
            insight={prediction.cmt}
            icon={MessageCircle}
            metricType="cmt"
          />
          <ScoreCard
            title="Score Liked (AI)"
            insight={prediction.liked}
            icon={Heart}
            metricType="liked"
            accentClass="text-shopee-orange"
          />
        </div>
      )}

      {showEventForm && (
        <form onSubmit={handleAddEvent} className="card mt-8 space-y-4">
          <h3 className="font-bold text-sage-800">Thêm event mới</h3>
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            <div>
              <label className="mb-1 block text-xs font-medium text-sage-600">Ngày</label>
              <input
                type="date"
                className="input-field"
                value={eventForm.timestamp}
                onChange={(e) => setEventForm({ ...eventForm, timestamp: e.target.value })}
              />
            </div>
            <div>
              <label className="mb-1 block text-xs font-medium text-sage-600">Đã bán</label>
              <input
                type="number"
                className="input-field"
                value={eventForm.historical_sold}
                onChange={(e) =>
                  setEventForm({ ...eventForm, historical_sold: Number(e.target.value) })
                }
              />
            </div>
            <div>
              <label className="mb-1 block text-xs font-medium text-sage-600">Lượt thích</label>
              <input
                type="number"
                className="input-field"
                value={eventForm.liked_count}
                onChange={(e) =>
                  setEventForm({ ...eventForm, liked_count: Number(e.target.value) })
                }
              />
            </div>
            <div>
              <label className="mb-1 block text-xs font-medium text-sage-600">Bình luận</label>
              <input
                type="number"
                className="input-field"
                value={eventForm.cmt_count}
                onChange={(e) =>
                  setEventForm({ ...eventForm, cmt_count: Number(e.target.value) })
                }
              />
            </div>
            <div>
              <label className="mb-1 block text-xs font-medium text-sage-600">Tồn kho</label>
              <input
                type="number"
                className="input-field"
                value={eventForm.stock}
                onChange={(e) =>
                  setEventForm({ ...eventForm, stock: Number(e.target.value) })
                }
              />
            </div>
            <div>
              <label className="mb-1 block text-xs font-medium text-sage-600">Rating</label>
              <input
                type="number"
                step="0.1"
                min={0}
                max={5}
                className="input-field"
                value={eventForm.rating_star}
                onChange={(e) =>
                  setEventForm({ ...eventForm, rating_star: Number(e.target.value) })
                }
              />
            </div>
            <div>
              <label className="mb-1 block text-xs font-medium text-sage-600">Rating count</label>
              <input
                type="number"
                className="input-field"
                value={eventForm.rating_count}
                onChange={(e) =>
                  setEventForm({ ...eventForm, rating_count: Number(e.target.value) })
                }
              />
            </div>
          </div>
          <button type="submit" disabled={actionLoading} className="btn-primary !rounded-xl">
            {actionLoading ? "Đang lưu..." : "Lưu event & predict"}
          </button>
        </form>
      )}

      {chartData.length > 0 ? (
        <div className="mt-8 grid gap-6 lg:grid-cols-2">
          <div className="card">
            <h3 className="mb-4 font-bold text-sage-800">Lịch sử bán hàng</h3>
            <ResponsiveContainer width="100%" height={280}>
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#c8d7c9" />
                <XAxis dataKey="date" tick={{ fontSize: 11 }} stroke="#5c8260" />
                <YAxis tick={{ fontSize: 11 }} stroke="#5c8260" />
                <Tooltip />
                <Legend />
                <Line
                  type="monotone"
                  dataKey="sold"
                  name="Đã bán"
                  stroke="#5c8260"
                  strokeWidth={2}
                  dot={{ r: 4 }}
                />
                <Line
                  type="monotone"
                  dataKey="stock"
                  name="Tồn kho"
                  stroke="#ee4d2d"
                  strokeWidth={2}
                  dot={{ r: 4 }}
                />
              </LineChart>
            </ResponsiveContainer>
          </div>

          <div className="card">
            <h3 className="mb-4 font-bold text-sage-800">Engagement</h3>
            <ResponsiveContainer width="100%" height={280}>
              <BarChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#c8d7c9" />
                <XAxis dataKey="date" tick={{ fontSize: 11 }} stroke="#5c8260" />
                <YAxis tick={{ fontSize: 11 }} stroke="#5c8260" />
                <Tooltip />
                <Legend />
                <Bar dataKey="liked" name="Lượt thích" fill="#5c8260" radius={[6, 6, 0, 0]} />
                <Bar dataKey="cmt" name="Bình luận" fill="#ee4d2d" radius={[6, 6, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      ) : (
        <div className="card mt-8 text-center text-sage-500">
          Chưa có event. Thêm event để bắt đầu theo dõi và dự đoán.
        </div>
      )}
    </div>
  );
}
