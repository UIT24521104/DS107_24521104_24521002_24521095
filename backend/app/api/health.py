from fastapi import APIRouter

from app.services.model_service import model_service

router = APIRouter(tags=["health"])


@router.get("/health")
def health_check() -> dict[str, str | bool | int | list[str]]:
    if not model_service.is_loaded:
        return {
            "status": "ok",
            "model_loaded": False,
        }

    metadata = model_service.metadata
    return {
        "status": "ok",
        "model_loaded": True,
        "version": str(metadata.get("version", "")),
        "model_type": str(metadata.get("model_type", "")),
        "n_features": int(metadata.get("n_features", len(model_service.feature_cols))),
        "targets": list(metadata.get("targets", [])),
        "cold_start_supported": bool(metadata.get("cold_start_supported", False)),
    }
