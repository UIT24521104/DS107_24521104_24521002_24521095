import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../api/client";

const defaultForm = {
  name: "",
  price: 150000,
  for_men: 0,
  for_women: 0,
  is_ao: 1,
  mat_cotton: 1,
};

export default function AddProductPage() {
  const navigate = useNavigate();
  const [form, setForm] = useState(defaultForm);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    setLoading(true);
    try {
      const result = await api.createProduct({
        name: form.name,
        price: Number(form.price),
        for_men: Number(form.for_men),
        for_women: Number(form.for_women),
        is_ao: Number(form.is_ao),
        mat_cotton: Number(form.mat_cotton),
      });
      navigate(`/dashboard/${result.product_id}`);
    } catch (err: unknown) {
      const msg =
        err && typeof err === "object" && "response" in err
          ? (err as { response?: { data?: { detail?: string } } }).response?.data?.detail
          : "Không thể tạo sản phẩm";
      setError(String(msg ?? "Lỗi không xác định"));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="mx-auto max-w-2xl px-4 py-10 sm:px-6">
      <h1 className="text-3xl font-bold text-sage-800">Thêm sản phẩm mới</h1>
      <p className="mt-2 text-sage-500">
        Đăng ký sản phẩm để theo dõi và dự đoán engagement
      </p>

      <form onSubmit={handleSubmit} className="card mt-8 space-y-5">
        <div>
          <label className="mb-1.5 block text-sm font-medium text-sage-700">
            Tên sản phẩm *
          </label>
          <input
            required
            className="input-field"
            value={form.name}
            onChange={(e) => setForm({ ...form, name: e.target.value })}
            placeholder="Áo thun cotton basic"
          />
        </div>

        <div>
          <label className="mb-1.5 block text-sm font-medium text-sage-700">
            Giá (VND) *
          </label>
          <input
            required
            type="number"
            min={0}
            className="input-field"
            value={form.price}
            onChange={(e) => setForm({ ...form, price: Number(e.target.value) })}
          />
        </div>

        <div className="grid gap-4 sm:grid-cols-2">
          <label className="flex items-center gap-2 text-sm text-sage-700">
            <input
              type="checkbox"
              checked={form.for_men === 1}
              onChange={(e) =>
                setForm({ ...form, for_men: e.target.checked ? 1 : 0 })
              }
              className="rounded border-sage-300 text-sage-600"
            />
            Dành cho nam
          </label>
          <label className="flex items-center gap-2 text-sm text-sage-700">
            <input
              type="checkbox"
              checked={form.for_women === 1}
              onChange={(e) =>
                setForm({ ...form, for_women: e.target.checked ? 1 : 0 })
              }
              className="rounded border-sage-300 text-sage-600"
            />
            Dành cho nữ
          </label>
          <label className="flex items-center gap-2 text-sm text-sage-700">
            <input
              type="checkbox"
              checked={form.is_ao === 1}
              onChange={(e) =>
                setForm({ ...form, is_ao: e.target.checked ? 1 : 0 })
              }
              className="rounded border-sage-300 text-sage-600"
            />
            Là áo
          </label>
          <label className="flex items-center gap-2 text-sm text-sage-700">
            <input
              type="checkbox"
              checked={form.mat_cotton === 1}
              onChange={(e) =>
                setForm({ ...form, mat_cotton: e.target.checked ? 1 : 0 })
              }
              className="rounded border-sage-300 text-sage-600"
            />
            Chất liệu cotton
          </label>
        </div>

        {error && (
          <p className="rounded-xl bg-red-50 px-4 py-3 text-sm text-red-700">{error}</p>
        )}

        <button type="submit" disabled={loading} className="btn-primary w-full !rounded-xl">
          {loading ? "Đang tạo..." : "Tạo sản phẩm & mở Dashboard"}
        </button>
      </form>
    </div>
  );
}
