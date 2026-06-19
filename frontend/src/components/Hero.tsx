import { Link } from "react-router-dom";
import { ArrowRight, Sparkles } from "lucide-react";
import { useState } from "react";

export default function Hero() {
  const [imgError, setImgError] = useState(false);

  return (
    <section className="relative overflow-hidden min-h-[420px] sm:min-h-[480px]">
      <div className="absolute inset-0">
        {!imgError && (
          <img
            src="/hero-banner.png"
            alt="DS107 Shop Demo"
            className="h-full w-full object-cover object-center"
            onError={() => setImgError(true)}
          />
        )}
        <div
          className={`absolute inset-0 ${
            imgError
              ? "bg-gradient-to-br from-shopee-orange via-shopee-yellow to-sage-600"
              : "bg-gradient-to-r from-sage-900/75 via-sage-800/60 to-sage-900/40"
          }`}
        />
      </div>

      <div className="relative mx-auto max-w-6xl px-4 py-20 sm:px-6 sm:py-28 lg:py-32">
        <div className="max-w-2xl">
          <span className="inline-flex items-center gap-1.5 rounded-full bg-sage-500/30 px-4 py-1.5 text-xs font-semibold text-white backdrop-blur-sm">
            <Sparkles className="h-3.5 w-3.5" />
            AI Product Analytics
          </span>

          <h1 className="mt-6 text-4xl font-extrabold leading-tight text-white sm:text-5xl lg:text-6xl">
            Phân tích sản phẩm
            <br />
            <span className="text-shopee-yellow">Shopee thông minh</span>
          </h1>

          <p className="mt-5 max-w-lg text-base leading-relaxed text-white/85 sm:text-lg">
            Dự đoán engagement (bình luận & lượt thích) cho sản phẩm thời trang
            với mô hình LightGBM — giao diện hiện đại, dữ liệu trực quan.
          </p>

          <div className="mt-8 flex flex-wrap gap-4">
            <Link to="/products" className="btn-primary bg-shopee-orange hover:bg-orange-600">
              Xem sản phẩm
              <ArrowRight className="h-4 w-4" />
            </Link>
            <Link to="/add-product" className="btn-secondary !border-white/30 !bg-white/10 !text-white hover:!bg-white/20">
              Thêm sản phẩm mới
            </Link>
          </div>
        </div>
      </div>
    </section>
  );
}
