import { Search } from "lucide-react";

interface SearchBarProps {
  search: string;
  onSearchChange: (value: string) => void;
}

export default function SearchBar({
  search,
  onSearchChange,
}: SearchBarProps) {
  return (
    <div className="mx-auto max-w-6xl px-4 sm:px-6">
      <div className="-mt-8 rounded-3xl bg-sage-200/90 p-4 shadow-lg backdrop-blur sm:p-6">
        <div className="flex flex-col gap-3 lg:flex-row lg:items-center">
          <div className="relative flex-1">
            <Search className="absolute left-4 top-1/2 h-5 w-5 -translate-y-1/2 text-sage-500" />
            <input
              type="text"
              placeholder="Tìm theo tên sản phẩm..."
              value={search}
              onChange={(e) => onSearchChange(e.target.value)}
              className="input-field !rounded-full !pl-12"
            />
          </div>

          <button type="button" className="btn-primary shrink-0">
            <Search className="h-4 w-4" />
            Tìm kiếm
          </button>
        </div>
      </div>
    </div>
  );
}
