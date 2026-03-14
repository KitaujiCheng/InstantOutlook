from __future__ import annotations

from typing import Any, Dict

from shapely.geometry import shape

from render_common import (
    apply_focus_extent,
    create_figure,
    draw_base_map,
    draw_compact_legend,
    draw_simple_info_box,
    save_png,
)

WARNING_STYLE = {
    "TOR": {"fill": "#FF0000", "edge": "#B00000", "alpha": 0.40},
    "SVR": {"fill": "#FFFF00", "edge": "#B0A000", "alpha": 0.40},
}


def render_warning_png(
    feature_collection: Dict[str, Any],
    organization: str,
    forecaster: str,
    width: int = 1630,
    height: int = 1110,
) -> bytes:
    fig, ax, pc = create_figure(width=width, height=height)
    draw_base_map(ax, pc, include_counties=True)
    focus_bounds = []

    for feat in feature_collection.get("features", []):
        wtype = str((feat.get("properties") or {}).get("type", "SVR")).upper()
        style = WARNING_STYLE.get(wtype, WARNING_STYLE["SVR"])

        geom = shape(feat.get("geometry")) if feat.get("geometry") else None
        if geom is None or geom.is_empty:
            continue

        geoms = []
        if geom.geom_type == "Polygon":
            geoms = [geom]
        elif geom.geom_type == "MultiPolygon":
            geoms = list(geom.geoms)

        for g in geoms:
            focus_bounds.append(g.bounds)
            ax.add_geometries(
                [g],
                crs=pc,
                facecolor=style["fill"],
                edgecolor=style["edge"],
                linewidth=2.3,
                alpha=style["alpha"],
                zorder=10,
            )

    apply_focus_extent(ax, pc, focus_bounds)

    draw_simple_info_box(
        fig=fig,
        title="Severe Weather Warning",
        forecaster=forecaster,
        organization=organization,
    )

    draw_compact_legend(
        fig,
        title="Alert Level",
        items=[
            {"fill": WARNING_STYLE["TOR"]["fill"], "edge": WARNING_STYLE["TOR"]["edge"], "label": "TOR"},
            {"fill": WARNING_STYLE["SVR"]["fill"], "edge": WARNING_STYLE["SVR"]["edge"], "label": "SVR"},
        ],
        x=0.82,
        y=0.05,
        w=0.15,
        h=0.145,
    )

    return save_png(fig)
