from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Dict, Optional, Tuple

import geopandas as gpd


def _project_root() -> Path:
    # backend/ 的上一级就是项目根 InstantOutlook
    return Path(__file__).resolve().parents[1]


def borders_dir() -> Path:
    return _project_root() / "borders"


def _try_read(path: Path) -> Optional[gpd.GeoDataFrame]:
    if not path.exists():
        return None
    gdf = gpd.read_file(path)
    # 统一到经纬度 EPSG:4326，便于 ax.add_geometries(crs=PlateCarree)
    if gdf.crs is None:
        gdf = gdf.set_crs("EPSG:4326")
    else:
        gdf = gdf.to_crs("EPSG:4326")
    return gdf


@lru_cache(maxsize=1)
def load_country_and_provinces() -> Tuple[Optional[gpd.GeoDataFrame], Optional[gpd.GeoDataFrame]]:
    bdir = borders_dir()

    country = None
    for p in (bdir / "country.geojson", bdir / "country.gpkg", bdir / "country.shp"):
        country = _try_read(p)
        if country is not None:
            break

    prov = None
    for p in (bdir / "provinces.geojson", bdir / "provinces.gpkg", bdir / "provinces.shp"):
        prov = _try_read(p)
        if prov is not None:
            break

    return country, prov


@lru_cache(maxsize=1)
def load_counties() -> Optional[gpd.GeoDataFrame]:
    """加载简化后的区县级边界（由 scripts/prepare_counties.py 预生成）。"""
    bdir = borders_dir()
    for p in (bdir / "counties_simplified.geojson", bdir / "counties.geojson", bdir / "counties.gpkg"):
        gdf = _try_read(p)
        if gdf is not None:
            return gdf
    return None


@lru_cache(maxsize=1)
def load_counties_lookup() -> Dict[str, object]:
    """Build gid->geometry index to avoid scanning all counties on each render."""
    gdf = load_counties()
    if gdf is None or gdf.empty:
        return {}

    lookup: Dict[str, object] = {}
    for _, row in gdf.iterrows():
        gid = row.get("GID_3")
        geom = row.get("geometry")
        if gid and geom is not None and not geom.is_empty:
            lookup[str(gid)] = geom
    return lookup
