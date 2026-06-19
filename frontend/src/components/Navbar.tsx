import { Link, NavLink } from "react-router-dom";
import { Home, Package, PlusCircle, Search } from "lucide-react";

const navLinkClass = ({ isActive }: { isActive: boolean }) =>
  `text-sm font-medium transition ${isActive ? "text-sage-700" : "text-sage-500 hover:text-sage-700"}`;

export default function Navbar() {
  return (
    <header className="sticky top-0 z-50 border-b border-sage-100 bg-cream-50/90 backdrop-blur-md">
      <div className="mx-auto flex max-w-6xl items-center justify-between gap-4 px-4 py-4 sm:px-6">
        <Link to="/" className="flex items-center gap-2">
          <span className="text-2xl font-extrabold tracking-tight text-sage-800">
            DS107
          </span>
          <span className="hidden rounded-full bg-shopee-orange px-2 py-0.5 text-xs font-bold text-white sm:inline">
            SHOP
          </span>
        </Link>

        <nav className="hidden items-center gap-8 md:flex">
          <NavLink to="/" className={navLinkClass} end>
            <span className="flex items-center gap-1.5">
              <Home className="h-4 w-4" />
              Trang chủ
            </span>
          </NavLink>
          <NavLink to="/products" className={navLinkClass}>
            <span className="flex items-center gap-1.5">
              <Package className="h-4 w-4" />
              Sản phẩm
            </span>
          </NavLink>
          <NavLink to="/add-product" className={navLinkClass}>
            <span className="flex items-center gap-1.5">
              <PlusCircle className="h-4 w-4" />
              Thêm SP
            </span>
          </NavLink>
        </nav>

        <div className="flex items-center gap-3">
          <Link
            to="/products"
            className="hidden rounded-full p-2 text-sage-600 transition hover:bg-sage-100 sm:flex"
            aria-label="Tìm kiếm"
          >
            <Search className="h-5 w-5" />
          </Link>
          <Link to="/add-product" className="btn-primary !py-2.5 !text-xs sm:!text-sm">
            <PlusCircle className="h-4 w-4" />
            Thêm sản phẩm
          </Link>
        </div>
      </div>
    </header>
  );
}
