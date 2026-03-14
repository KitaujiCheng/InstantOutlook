from __future__ import annotations

import io
from functools import lru_cache
from typing import Dict, Iterable, Sequence, Tuple

import cartopy.crs as ccrs
import cartopy.feature as cfeature
from cartopy.io import shapereader
import matplotlib
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
from matplotlib import font_manager

from borders_loader import load_counties, load_country_and_provinces

matplotlib.use("Agg")

DEFAULT_EXTENT = (73, 135, 18, 54)
BASE_COLORS = {
    "ocean": "#729fcf",
    "foreign_land": "#888888",
    "china_land": "#fffbea",
    "border": "#454544",
}


@lru_cache(maxsize=1)
def configure_matplotlib_fonts() -> None:
    """Set a CJK-friendly fallback chain to avoid tofu boxes."""
    candidates = [
        "Noto Sans CJK SC",
        "Noto Sans CJK JP",
        "WenQuanYi Zen Hei",
        "WenQuanYi Micro Hei",
        "Microsoft YaHei",
        "SimHei",
        "Arial Unicode MS",
    ]
    available = {f.name for f in font_manager.fontManager.ttflist}
    selected = [name for name in candidates if name in available]

    matplotlib.rcParams["font.family"] = "sans-serif"
    matplotlib.rcParams["font.sans-serif"] = selected + ["DejaVu Sans"]
    matplotlib.rcParams["axes.unicode_minus"] = False


def create_figure(width: int = 1630, height: int = 1110) -> Tuple[plt.Figure, plt.Axes, ccrs.CRS]:
    configure_matplotlib_fonts()
    proj = ccrs.LambertConformal(
        central_longitude=105,
        central_latitude=35,
        standard_parallels=(25, 47),
    )
    pc = ccrs.PlateCarree()
    dpi = 100
    fig = plt.figure(figsize=(width / dpi, height / dpi), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1], projection=proj)
    ax.set_extent(DEFAULT_EXTENT, crs=pc)
    return fig, ax, pc


def apply_focus_extent(ax: plt.Axes, pc: ccrs.CRS, bounds_list: Sequence[Tuple[float, float, float, float]]) -> None:
    """Zoom to target bounds while reserving extra left/bottom margin for info box."""
    valid = [b for b in bounds_list if b and len(b) == 4]
    if not valid:
        return

    minx = min(b[0] for b in valid)
    miny = min(b[1] for b in valid)
    maxx = max(b[2] for b in valid)
    maxy = max(b[3] for b in valid)

    if minx >= maxx or miny >= maxy:
        return

    span_x = max(maxx - minx, 2.0)
    span_y = max(maxy - miny, 1.6)

    # Asymmetric margins: extra room on left/bottom so overlays won't hide alerts.
    x0 = minx - span_x * 0.65
    x1 = maxx + span_x * 0.18
    y0 = miny - span_y * 0.60
    y1 = maxy + span_y * 0.22

    # Keep viewport inside the map domain used by the product.
    dx0, dx1, dy0, dy1 = DEFAULT_EXTENT
    x0 = max(dx0, x0)
    x1 = min(dx1, x1)
    y0 = max(dy0, y0)
    y1 = min(dy1, y1)

    if x0 < x1 and y0 < y1:
        ax.set_extent((x0, x1, y0, y1), crs=pc)


def draw_base_map(ax: plt.Axes, pc: ccrs.CRS, include_counties: bool = False) -> None:
    ax.set_facecolor(BASE_COLORS["ocean"])

    # Foreign land base.
    land = cfeature.NaturalEarthFeature(
        "physical", "land", "50m", edgecolor="none", facecolor=BASE_COLORS["foreign_land"]
    )
    ax.add_feature(land, zorder=0)

    country_gdf, prov_gdf = load_country_and_provinces()
    counties_gdf = load_counties() if include_counties else None

    # Domestic land overlay.
    if country_gdf is not None and not country_gdf.empty:
        ax.add_geometries(
            country_gdf.geometry,
            crs=pc,
            facecolor=BASE_COLORS["china_land"],
            edgecolor="none",
            zorder=1,
        )

    # Fallback Taiwan geometry when local border data does not include it.
    tw_geoms = _load_taiwan_fallback_geometries()
    if tw_geoms:
        ax.add_geometries(
            tw_geoms,
            crs=pc,
            facecolor=BASE_COLORS["china_land"],
            edgecolor="none",
            zorder=1,
        )

    ax.add_feature(
        cfeature.COASTLINE.with_scale("50m"),
        linewidth=0.7,
        edgecolor=BASE_COLORS["border"],
        zorder=2,
    )

    if country_gdf is not None and not country_gdf.empty:
        ax.add_geometries(
            country_gdf.geometry,
            crs=pc,
            facecolor="none",
            edgecolor=BASE_COLORS["border"],
            linewidth=0.9,
            zorder=3,
        )

    if tw_geoms:
        ax.add_geometries(
            tw_geoms,
            crs=pc,
            facecolor="none",
            edgecolor=BASE_COLORS["border"],
            linewidth=0.7,
            zorder=3,
        )

    if prov_gdf is not None and not prov_gdf.empty:
        ax.add_geometries(
            prov_gdf.geometry,
            crs=pc,
            facecolor="none",
            edgecolor=BASE_COLORS["border"],
            linewidth=0.5,
            zorder=20,
        )

    if counties_gdf is not None and not counties_gdf.empty:
        ax.add_geometries(
            counties_gdf.geometry,
            crs=pc,
            facecolor="none",
            edgecolor=BASE_COLORS["border"],
            linewidth=0.2,
            alpha=0.9,
            zorder=4,
        )

    if hasattr(ax, "outline_patch"):
        ax.outline_patch.set_visible(False)
    elif hasattr(ax, "spines"):
        for spine in ax.spines.values():
            spine.set_visible(False)


def draw_outlook_info_box(
    fig: plt.Figure,
    day: int,
    organization: str,
    forecaster: str,
    issued_time: str,
    valid_start: str,
    valid_end: str,
) -> None:
    box_x, box_y, box_w, box_h = 0.02, 0.02, 0.37, 0.24
    box = mpatches.FancyBboxPatch(
        (box_x, box_y),
        box_w,
        box_h,
        transform=fig.transFigure,
        boxstyle="round,pad=0.003,rounding_size=0.006",
        facecolor="white",
        edgecolor="#222222",
        linewidth=1.1,
    )
    fig.patches.append(box)

    org = (organization or "").strip()
    first_line = f"{org} Day{day} Categorical Outlook" if org else f"Day{day} Categorical Outlook"
    valid_text = f"{valid_start or '1200Z Tue 03/10'} - {valid_end or '1200Z Wed 03/11'}"

    fig.text(box_x + 0.012, box_y + box_h - 0.035, first_line, fontsize=19, fontweight="bold", ha="left", va="center")
    fig.text(box_x + 0.012, box_y + box_h - 0.072, f"Issued: {issued_time or '0600Z 03/09/2026'}", fontsize=15, ha="left", va="center")
    fig.text(box_x + 0.012, box_y + box_h - 0.105, f"Valid: {valid_text}", fontsize=15, ha="left", va="center")
    fig.text(box_x + 0.012, box_y + box_h - 0.138, f"Forecaster: {forecaster or 'Anonymous'}", fontsize=15, ha="left", va="center")
    fig.text(
        box_x + 0.012,
        box_y + box_h - 0.168,
        org,
        fontsize=16,
        color="#0e4897",
        alpha=0.90,
        ha="left",
        va="center",
    )
    fig.text(
        box_x + 0.012,
        box_y + 0.018,
        "台湾岛及其附属岛屿资料暂缺",
        fontsize=14,
        fontweight="bold",
        ha="left",
        va="center",
    )


def draw_simple_info_box(fig: plt.Figure, title: str, forecaster: str, organization: str) -> None:
    box_x, box_y, box_w, box_h = 0.02, 0.02, 0.34, 0.15
    box = mpatches.FancyBboxPatch(
        (box_x, box_y),
        box_w,
        box_h,
        transform=fig.transFigure,
        boxstyle="round,pad=0.003,rounding_size=0.006",
        facecolor="white",
        edgecolor="#222222",
        linewidth=1.1,
    )
    fig.patches.append(box)

    fig.text(box_x + 0.012, box_y + box_h - 0.035, title, fontsize=19, fontweight="bold", ha="left", va="center")
    fig.text(box_x + 0.012, box_y + box_h - 0.072, f"Forecaster: {forecaster or 'Anonymous'}", fontsize=15, ha="left", va="center")
    fig.text(box_x + 0.012, box_y + box_h - 0.105, f"{organization or ''}", fontsize=15, ha="left", va="center")
    fig.text(
        box_x + 0.012,
        box_y + 0.018,
        "台湾岛及其附属岛屿资料暂缺",
        fontsize=14,
        fontweight="bold",
        ha="left",
        va="center",
    )


def draw_compact_legend(
    fig: plt.Figure,
    title: str,
    items: Iterable[Dict[str, str]],
    x: float,
    y: float,
    w: float,
    h: float,
) -> None:
    leg = mpatches.FancyBboxPatch(
        (x, y),
        w,
        h,
        transform=fig.transFigure,
        boxstyle="round,pad=0.003,rounding_size=0.006",
        facecolor="white",
        edgecolor="#222222",
        linewidth=1.1,
    )
    fig.patches.append(leg)
    fig.text(x + w / 2, y + h - 0.03, title, fontsize=12, fontweight="bold", ha="center", va="center")

    item_list = list(items)
    dy = (h - 0.06) / max(len(item_list), 1)
    for i, item in enumerate(item_list):
        y0 = y + h - 0.06 - i * dy - dy / 2
        rect_x = x + 0.02
        rect_w = 0.028
        rect_h = 0.018
        rect = mpatches.Rectangle(
            (rect_x, y0 - rect_h / 2),
            rect_w,
            rect_h,
            transform=fig.transFigure,
            facecolor=item["fill"],
            edgecolor=item.get("edge", "#333333"),
            linewidth=1.1,
            alpha=float(item.get("alpha", 0.7)),
        )
        fig.patches.append(rect)
        if item.get("number"):
            fig.text(
                rect_x + rect_w / 2,
                y0,
                item["number"],
                fontsize=9,
                color="#000000",
                ha="center",
                va="center",
                weight="bold",
                bbox={
                    "boxstyle": "circle,pad=0.08",
                    "facecolor": "white",
                    "edgecolor": "none",
                    "linewidth": 0
                },
            )
        fig.text(x + 0.055, y0, item["label"], fontsize=11, ha="left", va="center")


def save_png(fig: plt.Figure) -> bytes:
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=100, bbox_inches=None, pad_inches=0)
    plt.close(fig)
    return buf.getvalue()


@lru_cache(maxsize=1)
def _load_taiwan_fallback_geometries() -> Tuple[object, ...]:
    """Load Taiwan from Natural Earth as fallback if local borders miss it."""
    try:
        shp = shapereader.natural_earth(resolution="50m", category="cultural", name="admin_0_countries")
        reader = shapereader.Reader(shp)
        geoms = []
        for rec in reader.records():
            attrs = rec.attributes
            if attrs.get("NAME_EN") == "Taiwan" or attrs.get("NAME") == "Taiwan":
                geoms.append(rec.geometry)
        return tuple(geoms)
    except Exception:
        return tuple()
