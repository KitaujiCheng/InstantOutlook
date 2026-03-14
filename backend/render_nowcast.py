from __future__ import annotations

from typing import Dict, List

from borders_loader import load_counties_lookup
from render_common import (
    apply_focus_extent,
    create_figure,
    draw_base_map,
    draw_compact_legend,
    draw_simple_info_box,
    save_png,
)

ALERT_COLORS = {
    "RED": {"fill": "#FF0000", "edge": "#B00000", "alpha": 0.50, "label": "Red"},
    "ORANGE": {"fill": "#FF8C00", "edge": "#B85F00", "alpha": 0.50, "label": "Orange"},
    "YELLOW": {"fill": "#FFD700", "edge": "#B59A00", "alpha": 0.50, "label": "Yellow"},
    "BLUE": {"fill": "#3BAEF5", "edge": "#1E78B1", "alpha": 0.50, "label": "Blue"},
}


def render_nowcast_png(
    county_alerts: List[Dict[str, str]],
    organization: str,
    forecaster: str,
    width: int = 1630,
    height: int = 1110,
) -> bytes:
    fig, ax, pc = create_figure(width=width, height=height)
    draw_base_map(ax, pc, include_counties=True)

    lookup = load_counties_lookup()
    focus_bounds = []
    for alert in county_alerts:
        gid = str(alert.get("gid", "")).strip()
        color_key = str(alert.get("color", "BLUE")).upper()
        geom = lookup.get(gid)
        if geom is None:
            continue
        focus_bounds.append(geom.bounds)
        style = ALERT_COLORS.get(color_key, ALERT_COLORS["BLUE"])
        ax.add_geometries(
            [geom],
            crs=pc,
            facecolor=style["fill"],
            edgecolor=style["edge"],
            linewidth=0.7,
            alpha=style["alpha"],
            zorder=10,
        )

    apply_focus_extent(ax, pc, focus_bounds)

    draw_simple_info_box(
        fig=fig,
        title="Severe Weather Nowcast",
        forecaster=forecaster,
        organization=organization,
    )

    draw_compact_legend(
        fig,
        title="Alert Level",
        items=[
            {"fill": ALERT_COLORS["RED"]["fill"], "edge": ALERT_COLORS["RED"]["edge"], "label": "Red"},
            {"fill": ALERT_COLORS["ORANGE"]["fill"], "edge": ALERT_COLORS["ORANGE"]["edge"], "label": "Orange"},
            {"fill": ALERT_COLORS["YELLOW"]["fill"], "edge": ALERT_COLORS["YELLOW"]["edge"], "label": "Yellow"},
            {"fill": ALERT_COLORS["BLUE"]["fill"], "edge": ALERT_COLORS["BLUE"]["edge"], "label": "Blue"},
        ],
        x=0.82,
        y=0.05,
        w=0.15,
        h=0.19,
    )
    return save_png(fig)
