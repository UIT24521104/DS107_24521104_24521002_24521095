import { useEffect, useState } from "react";
import SearchBar from "../components/SearchBar";
import ProductCard from "../components/ProductCard";
import { api } from "../api/client";
import type { Product } from "../types";

export default function ProductsPage() {
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState("");

  useEffect(() => {
    api.listProducts()
      .then(setProducts)
      .catch(() => setProducts([]))
      .finally(() => setLoading(false));
  }, []);

  const filtered = products.filter((p) => {
    return p.name.toLowerCase().includes(search.toLowerCase());
  });

  return (
    <div className="py-8">
      <div className="mx-auto max-w-6xl px-4 sm:px-6">
        <h1 className="text-3xl font-bold text-sage-800">Danh sách sản phẩm</h1>
        <p className="mt-2 text-sage-500">
          Tất cả sản phẩm đã đăng ký — click Dashboard để phân tích
        </p>
      </div>

      <div className="mt-8">
        <SearchBar
          search={search}
          onSearchChange={setSearch}
        />
      </div>

      <div className="mx-auto max-w-6xl px-4 py-10 sm:px-6">
        {loading ? (
          <p className="text-center text-sage-500">Đang tải...</p>
        ) : filtered.length === 0 ? (
          <p className="text-center text-sage-500">Không tìm thấy sản phẩm.</p>
        ) : (
          <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
            {filtered.map((product) => (
              <ProductCard key={product.product_id} product={product} />
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
