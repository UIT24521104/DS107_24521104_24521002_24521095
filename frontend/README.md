# DS107 Shop Demo — Frontend

React + Vite + Tailwind CSS frontend cho Shopee Product Analytics API.

## Cài đặt

```powershell
cd e:\DS107-WEB2\frontend

# Copy ảnh hero (bắt buộc, chạy 1 lần)
powershell -ExecutionPolicy Bypass -File scripts\copy-hero.ps1

npm install
```

## Chạy dev

Backend phải chạy trước tại `http://localhost:8000`:

```powershell
cd e:\DS107-WEB2\backend
.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

Frontend:

```powershell
cd e:\DS107-WEB2\frontend
npm run dev
```

Mở http://localhost:5173

## API proxy

Vite proxy `/api` → `http://localhost:8000` (cấu hình trong `vite.config.ts`).

## Tính năng

- Hero banner DS107 Shop Demo
- Danh sách & tìm kiếm sản phẩm
- Thêm sản phẩm mới
- Dashboard: biểu đồ, thêm event, Predict & Analyze AI
- Kiểm tra trạng thái model ML (`/health`)

## Dependencies

Xem `package.json` và `requirements.txt`.
