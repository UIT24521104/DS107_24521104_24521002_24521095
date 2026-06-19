from contextlib import asynccontextmanager
from collections.abc import AsyncIterator

from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from app.api import dashboard, events, health, prediction, products
from app.database.database import init_db
from app.database.database import SessionLocal
from app.services.model_service import model_service
from app.services.score_distribution_service import score_distribution_service


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    import logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger("app")
    init_db()
    try:
        model_service.load_models()
    except FileNotFoundError as e:
        logger.warning("Models not found, running in cold-start mode: %s", e)
    db = SessionLocal()
    try:
        score_distribution_service.ensure_loaded(
            db, model_service.metadata if model_service.is_loaded else None
        )
    except RuntimeError:
        pass
    finally:
        db.close()
    yield


app = FastAPI(
    title="Shopee Product Analytics API",
    description="AI-powered backend for Shopee product engagement prediction",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api")
app.include_router(products.router, prefix="/api")
app.include_router(events.router, prefix="/api")
app.include_router(dashboard.router, prefix="/api")
app.include_router(prediction.router, prefix="/api")

STATIC_DIR = Path(__file__).resolve().parent / "static"
if STATIC_DIR.is_dir():
    app.mount("/assets", StaticFiles(directory=str(STATIC_DIR / "assets")), name="static")

    @app.middleware("http")
    async def _static_or_spa(request: Request, call_next):
        if not request.url.path.startswith("/api"):
            file_path = STATIC_DIR / request.url.path.lstrip("/")
            if file_path.is_file():
                return FileResponse(file_path)
        response = await call_next(request)
        if response.status_code == 404 and not request.url.path.startswith("/api"):
            return FileResponse(STATIC_DIR / "index.html")
        return response


@app.exception_handler(Exception)
async def global_exception_handler(_request: Request, exc: Exception) -> JSONResponse:
    if isinstance(exc, HTTPException):
        raise exc
    return JSONResponse(
        status_code=500,
        content={"detail": str(exc)},
    )
