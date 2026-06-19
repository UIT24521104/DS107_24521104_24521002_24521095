# DS107-WEB2 — Shopee Product Analytics

Hệ thống phân tích và dự đoán engagement (bình luận, lượt thích) cho sản phẩm thời trang Shopee sử dụng LightGBM.

**Kiến trúc:** FastAPI + React + SQLite + LightGBM

---

## Cấu trúc thư mục

```
E:\DS107-WEB2\
├── backend/              # Python FastAPI backend
│   ├── app/
│   │   ├── api/          # Router xử lý request (health, products, events, dashboard, prediction)
│   │   ├── database/     # SQLAlchemy models + database engine
│   │   ├── schemas/      # Pydantic request/response models
│   │   ├── services/     # Business logic (feature engineering, model, prediction, score distribution)
│   │   └── main.py       # App chính, lifespan, CORS, static serving
│   ├── scripts/          # Tiện ích (seed DB, sync scores, generate placeholder models)
│   ├── requirements.txt  # Python dependencies
│   └── Dockerfile        # Docker build cho backend (dùng trong multi-stage)
│
├── frontend/             # React + Vite + Tailwind CSS
│   ├── src/
│   │   ├── api/          # Axios client gọi backend
│   │   ├── components/   # UI components (ScoreCard, GaugeChart, ProductCard, Hero...)
│   │   ├── pages/        # Trang: Home, Products, AddProduct, Dashboard
│   │   └── types/        # TypeScript interfaces
│   ├── public/           # Static assets (hero-banner.png)
│   ├── package.json      # Node dependencies
│   └── vite.config.ts    # Vite config + proxy
│
├── models/               # ML model artifacts (pickle files)
│   ├── model_cmt.pkl       # LightGBM regressor — score_cmt
│   ├── model_liked.pkl     # LightGBM regressor — score_liked
│   ├── scaler_cmt.pkl      # RobustScaler — cmt features
│   ├── scaler_liked.pkl    # RobustScaler — liked features
│   ├── feature_cols.pkl    # Danh sách 34 feature columns
│   └── model_metadata.pkl  # Metadata (version, score_distributions...)
│
├── data_and_model_training/   # (Optional) Huấn luyện model
│   ├── data_files/            # Raw Excel files từ Shopee
│   ├── data_merged/           # CSV đã gộp
│   ├── train_models/          # Jupyter notebook training
│   ├── llm_generation/        # LLM data generation notebook
│   └── crawl_data.py          # Script crawl dữ liệu
│
├── storage/              # SQLite database (runtime, không track git)
│   └── shopee.db
│
├── Dockerfile            # Multi-stage Docker build (production)
├── docker-compose.yml    # Docker Compose (1 service: app)
├── MIEUTA.md             # Mô tả luồng dữ liệu chi tiết
└── .gitignore            # Git ignore rules
```

## Công nghệ

| Layer | Công nghệ |
|-------|-----------|
| Backend | Python 3.13, FastAPI, SQLAlchemy, Pydantic |
| Database | SQLite (WAL mode) |
| ML | LightGBM, scikit-learn (RobustScaler), joblib |
| Frontend | React 18, TypeScript, Vite, Tailwind CSS, Recharts |
| Infra | Docker, Docker Compose |

## Cách chạy

### Local (dev)

**Backend:**
```powershell
cd backend
.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload  # http://localhost:8000
```

**Frontend (cửa sổ riêng):**
```powershell
cd frontend
npm install
npm run dev  # http://localhost:5173
```

> **Lưu ý:** Vite proxy chuyển `/api/*` → `http://localhost:8000`. Không cần CORS khi dev.

### Docker (production)

```powershell
docker compose up -d --build
# http://localhost:8080
```

### Docker Hub

```powershell
docker pull hoainam245/ds107-web2:latest
docker run -d -p 8080:8000 -v ./models:/models --name ds107-web2 hoainam245/ds107-web2:latest
```

Không cần model files (cold-start mode):
```powershell
docker run -d -p 8080:8000 --name ds107-web2 hoainam245/ds107-web2:latest
```

## API Endpoints

Tất cả route dưới prefix `/api`.

| Method | Path | Mô tả |
|--------|------|-------|
| GET | `/api/health` | Kiểm tra server + model status |
| POST | `/api/products` | Tạo sản phẩm mới |
| GET | `/api/products` | Danh sách sản phẩm |
| GET | `/api/products/{id}` | Chi tiết sản phẩm |
| POST | `/api/events` | Thêm event mới (kèm predict nếu có model) |
| GET | `/api/events/{product_id}` | Lịch sử events |
| GET | `/api/dashboard/{product_id}` | Dashboard (thông tin + biểu đồ) |
| POST | `/api/predict/{product_id}` | Dự đoán engagement |
| POST | `/api/analyze/{product_id}` | Dashboard + dự đoán (1 lần gọi) |

## Pipeline dự đoán

```
Product + Events
    ↓
feature_service: 34 features (static + lag + delta/growth + obs_rank)
    ↓
features_to_array() → numpy array (theo thứ tự feature_cols)
    ↓
model_service: scaler.transform() → model.predict()
    ↓
score_cmt + score_liked (raw scores)
    ↓
score_distribution_service: percentile → tier → rank → description
    ↓
PredictionScores {score_cmt, score_liked, cmt: {...}, liked: {...}}
```

## File mô tả chi tiết

Xem [MIEUTA.md](MIEUTA.md) cho luồng dữ liệu đầy đủ (input/output từng API, database schema, file roles).
