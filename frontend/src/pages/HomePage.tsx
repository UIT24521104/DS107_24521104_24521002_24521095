import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { BarChart3, Package, TrendingUp } from "lucide-react";
import Hero from "../components/Hero";
import SearchBar from "../components/SearchBar";
import ProductCard from "../components/ProductCard";
import StatusBadge from "../components/StatusBadge";
import { api } from "../api/client";
import type { HealthResponse, Product } from "../types";

export default function HomePage() {
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [healthLoading, setHealthLoading] = useState(true);
  const [products, setProducts] = useState<Product[]>([]);
  const [search, setSearch] = useState("");

  useEffect(() => {
    api.health()
      .then(setHealth)
      .catch(() => setHealth({ status: "error", model_loaded: false }))
      .finally(() => setHealthLoading(false));

    api.listProducts().then(setProducts).catch(() => setProducts([]));
  }, []);

  const filtered = products.filter((p) => {
    return p.name.toLowerCase().includes(search.toLowerCase());
  });

  const featured = filtered.slice(0, 3);

  return (
    <>
      <Hero />
      <SearchBar
        search={search}
        onSearchChange={setSearch}
      />

      <section className="mx-auto max-w-6xl px-4 py-16 sm:px-6">
        <div className="flex flex-col items-start justify-between gap-4 sm:flex-row sm:items-center">
          <div>
            <h2 className="text-2xl font-bold text-sage-800 sm:text-3xl">
              Chào mừng đến DS107 Shop
            </h2>
            <p className="mt-2 text-sage-500">
              Theo dõi và dự đoán engagement sản phẩm Shopee với AI
            </p>
          </div>
          <StatusBadge health={health} loading={healthLoading} />
        </div>

        <div className="mt-10 grid gap-6 md:grid-cols-3">
          <div className="card flex items-start gap-4">
            <div className="rounded-xl bg-sage-100 p-3">
              <Package className="h-6 w-6 text-sage-600" />
            </div>
            <div>
              <p className="font-bold text-sage-800">{products.length} sản phẩm</p>
              <p className="text-sm text-sage-500">Đã đăng ký trong hệ thống</p>
            </div>
          </div>
          <div className="card flex items-start gap-4">
            <div className="rounded-xl bg-sage-100 p-3">
              <TrendingUp className="h-6 w-6 text-sage-600" />
            </div>
            <div>
              <p className="font-bold text-sage-800">Dự đoán AI</p>
              <p className="text-sm text-sage-500">Score CMT & Lượt thích</p>
            </div>
          </div>
          <div className="card flex items-start gap-4">
            <div className="rounded-xl bg-sage-100 p-3">
              <BarChart3 className="h-6 w-6 text-sage-600" />
            </div>
            <div>
              <p className="font-bold text-sage-800">Dashboard</p>
              <p className="text-sm text-sage-500">Biểu đồ lịch sử bán hàng</p>
            </div>
          </div>
        </div>
      </section>

      <section className="bg-cream-50 py-16">
        <div className="mx-auto max-w-6xl px-4 sm:px-6">
          <div className="text-center">
            <h2 className="text-2xl font-bold text-sage-700 sm:text-3xl">
              Sản phẩm nổi bật
            </h2>
            <p className="mt-2 text-sage-500">
              Khám phá và phân tích engagement với mô hình ML
            </p>
          </div>

          {featured.length === 0 ? (
            <div className="mt-10 text-center">
              <p className="text-sage-500">Chưa có sản phẩm. Hãy thêm sản phẩm mới!</p>
              <Link to="/add-product" className="btn-primary mt-4">
                Thêm sản phẩm
              </Link>
            </div>
          ) : (
            <div className="mt-10 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
              {featured.map((product) => (
                <ProductCard key={product.product_id} product={product} />
              ))}
            </div>
          )}

          {filtered.length > 3 && (
            <div className="mt-8 text-center">
              <Link to="/products" className="btn-secondary">
                Xem tất cả ({filtered.length})
              </Link>
            </div>
          )}
        </div>
      </section>
    </>
  );
}
