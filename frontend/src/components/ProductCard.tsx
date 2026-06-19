import { Link } from "react-router-dom";
import { BarChart3, Heart, MessageCircle, Tag } from "lucide-react";
import type { Product } from "../types";
import { formatPrice } from "../api/client";

interface ProductCardProps {
  product: Product;
}

export default function ProductCard({ product }: ProductCardProps) {
  const tags: string[] = [];
  if (product.for_men) tags.push("Nam");
  if (product.for_women) tags.push("Nữ");
  if (product.mat_cotton) tags.push("Cotton");
  if (product.is_ao) tags.push("Áo");
  if (product.is_quan) tags.push("Quần");

  return (
    <article className="card group overflow-hidden transition hover:shadow-md hover:ring-sage-200">
      <div className="relative mb-4 aspect-[4/3] overflow-hidden rounded-xl bg-gradient-to-br from-sage-100 to-sage-200">
        <div className="absolute inset-0 flex items-center justify-center">
          <Tag className="h-12 w-12 text-sage-400/60" />
        </div>
        <div className="absolute bottom-3 left-3 rounded-full bg-shopee-orange px-3 py-1 text-xs font-bold text-white">
          #{product.product_id}
        </div>
      </div>

      <h3 className="text-lg font-bold text-sage-800 line-clamp-2">{product.name}</h3>

      <p className="mt-2 text-xl font-extrabold text-shopee-orange">
        {formatPrice(product.price)}
      </p>

      <div className="mt-3 flex flex-wrap gap-1.5">
        {tags.slice(0, 4).map((tag) => (
          <span
            key={tag}
            className="rounded-full bg-sage-100 px-2.5 py-0.5 text-xs font-medium text-sage-600"
          >
            {tag}
          </span>
        ))}
      </div>

      <div className="mt-4 flex items-center gap-4 text-xs text-sage-500">
        <span className="flex items-center gap-1">
          <MessageCircle className="h-3.5 w-3.5" />
          CMT AI
        </span>
        <span className="flex items-center gap-1">
          <Heart className="h-3.5 w-3.5" />
          Like AI
        </span>
      </div>

      <Link
        to={`/dashboard/${product.product_id}`}
        className="btn-primary mt-5 w-full !rounded-xl group-hover:bg-sage-700"
      >
        <BarChart3 className="h-4 w-4" />
        Xem Dashboard
      </Link>
    </article>
  );
}
