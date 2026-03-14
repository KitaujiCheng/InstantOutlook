from pathlib import Path
from typing import Any, Dict, List

from fastapi import FastAPI
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from render_outlook import render_outlook_png
from render_nowcast import render_nowcast_png
from render_warning import render_warning_png

app = FastAPI(title="InstantOutlook")

PROJECT_ROOT = Path(__file__).resolve().parents[1]
FRONTEND_DIR = PROJECT_ROOT / "frontend"
BORDERS_DIR = PROJECT_ROOT / "borders"


# ─── Models ────────────────────────────────────────────────────────

class OutlookRenderRequest(BaseModel):
    geojson: Dict[str, Any]
    organization: str = ""
    forecaster: str = "Anonymous"
    issued_time: str = "0600Z 03/09/2026"
    valid_start: str = "1200Z Tue 03/10"
    valid_end: str = "1200Z Wed 03/11"
    day: int = 1


class CountyAlert(BaseModel):
    gid: str
    color: str  # RED / ORANGE / YELLOW / BLUE


class NowcastRenderRequest(BaseModel):
    county_alerts: List[CountyAlert]
    organization: str = ""
    forecaster: str = "Anonymous"


class WarningRenderRequest(BaseModel):
    geojson: Dict[str, Any]
    organization: str = ""
    forecaster: str = "Anonymous"


# ─── API routes ────────────────────────────────────────────────────

@app.get("/health")
def health():
    return {"ok": True}


@app.get("/api/borders/{name}")
def get_border(name: str):
    """返回 borders/ 下的 GeoJSON 文件（如 provinces, counties_simplified）。"""
    safe_name = Path(name).name  # 防止路径遍历
    for ext in (".geojson", ".json"):
        p = BORDERS_DIR / f"{safe_name}{ext}"
        if p.exists():
            return FileResponse(p, media_type="application/geo+json")
    return Response(status_code=404, content="not found")


@app.post("/render/outlook")
def render_outlook(req: OutlookRenderRequest):
    png = render_outlook_png(
        feature_collection=req.geojson,
        organization=req.organization,
        forecaster=req.forecaster,
        issued_time=req.issued_time,
        valid_start=req.valid_start,
        valid_end=req.valid_end,
        day=req.day,
    )
    return Response(content=png, media_type="image/png")


@app.post("/render/nowcast")
def render_nowcast(req: NowcastRenderRequest):
    png = render_nowcast_png(
        county_alerts=[a.model_dump() for a in req.county_alerts],
        organization=req.organization,
        forecaster=req.forecaster,
    )
    return Response(content=png, media_type="image/png")


@app.post("/render/warning")
def render_warning(req: WarningRenderRequest):
    png = render_warning_png(
        feature_collection=req.geojson,
        organization=req.organization,
        forecaster=req.forecaster,
    )
    return Response(content=png, media_type="image/png")


# ─── 前端静态文件 ──────────────────────────────────────────────────

@app.get("/")
def index():
    return FileResponse(FRONTEND_DIR / "index.html")


# mount 放在最后，避免覆盖 API 路由
app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="frontend")
