from __future__ import annotations

from typing import Any, Dict

from shapely.geometry import shape

from render_common import create_figure, draw_base_map, draw_compact_legend, draw_outlook_info_box, save_png

LEVELS = ["TSTM", "MRGL", "SLGT", "ENH", "MDT", "HIGH"]

# Mode A required colors, with 10% transparency (= 90% opaque).
LEVEL_STYLE = {
	"TSTM": {"fill": "#c1e9c1", "edge": "#55bb55", "alpha": 0.90},
	"MRGL": {"fill": "#66a366", "edge": "#005500", "alpha": 0.90},
	"SLGT": {"fill": "#ffe066", "edge": "#ddaa00", "alpha": 0.90},
	"ENH": {"fill": "#ffa366", "edge": "#ff6600", "alpha": 0.90},
	"MDT": {"fill": "#e06666", "edge": "#cc0000", "alpha": 0.90},
	"HIGH": {"fill": "#cc00cc", "edge": "#cc00cc", "alpha": 0.90},
}


def _sort_level(feature: Dict[str, Any]) -> int:
	lvl = (feature.get("properties") or {}).get("level", "TSTM")
	return LEVELS.index(lvl) if lvl in LEVELS else 0


def render_outlook_png(
	feature_collection: Dict[str, Any],
	day: int,
	organization: str,
	forecaster: str,
	issued_time: str,
	valid_start: str,
	valid_end: str,
	width: int = 1630,
	height: int = 1110,
) -> bytes:
	fig, ax, pc = create_figure(width=width, height=height)
	draw_base_map(ax, pc, include_counties=False)

	feats = feature_collection.get("features", [])
	pairs = [(_sort_level(f), f) for f in feats]
	pairs.sort(key=lambda x: x[0])

	for level_index, feat in pairs:
		lvl = (feat.get("properties") or {}).get("level", "TSTM")
		style = LEVEL_STYLE.get(lvl, LEVEL_STYLE["TSTM"])

		geom = shape(feat.get("geometry")) if feat.get("geometry") else None
		if geom is None or geom.is_empty:
			continue

		geoms = []
		if geom.geom_type == "Polygon":
			geoms = [geom]
		elif geom.geom_type == "MultiPolygon":
			geoms = list(geom.geoms)

		for g in geoms:
			ax.add_geometries(
				[g],
				crs=pc,
				facecolor=style["fill"],
				edgecolor=style["edge"],
				linewidth=2.0 if lvl != "TSTM" else 1.7,
				alpha=style["alpha"],
				zorder=10 + level_index,
			)

	draw_outlook_info_box(
		fig=fig,
		day=day,
		organization=organization,
		forecaster=forecaster,
		issued_time=issued_time,
		valid_start=valid_start,
		valid_end=valid_end,
	)

	legend_items = [
		{"fill": LEVEL_STYLE["HIGH"]["fill"], "edge": LEVEL_STYLE["HIGH"]["edge"], "alpha": "0.90", "label": "High", "number": "5"},
		{"fill": LEVEL_STYLE["MDT"]["fill"], "edge": LEVEL_STYLE["MDT"]["edge"], "alpha": "0.90", "label": "Moderate", "number": "4"},
		{"fill": LEVEL_STYLE["ENH"]["fill"], "edge": LEVEL_STYLE["ENH"]["edge"], "alpha": "0.90", "label": "Enhanced", "number": "3"},
		{"fill": LEVEL_STYLE["SLGT"]["fill"], "edge": LEVEL_STYLE["SLGT"]["edge"], "alpha": "0.90", "label": "Slight", "number": "2"},
		{"fill": LEVEL_STYLE["MRGL"]["fill"], "edge": LEVEL_STYLE["MRGL"]["edge"], "alpha": "0.90", "label": "Marginal", "number": "1"},
		{"fill": LEVEL_STYLE["TSTM"]["fill"], "edge": LEVEL_STYLE["TSTM"]["edge"], "alpha": "0.90", "label": "Thunderstorms"},
	]
	draw_compact_legend(
		fig,
		title="Risk Level",
		items=legend_items,
		x=0.80,
		y=0.045,
		w=0.17,
		h=0.255,
	)

	return save_png(fig)
