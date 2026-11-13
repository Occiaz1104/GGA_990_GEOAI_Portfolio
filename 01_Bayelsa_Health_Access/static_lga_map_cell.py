# [Added for portfolio] Static LGA choropleth saved as PNG (adapted from the lecturer's Kaduna worked solution)
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

fig, ax = plt.subplots(figsize=(9, 9.5))
lga_stats.plot(column="pct_accessible", cmap="RdYlGn", vmin=0, vmax=100, ax=ax,
               edgecolor="black", linewidth=0.6, legend=True,
               legend_kwds={"label": "% of facilities within 5 km of a major road",
                            "shrink": 0.55, "orientation": "horizontal", "pad": 0.04},
               missing_kwds={"color": "white", "hatch": "///", "edgecolor": "grey"})
roads_u.clip(bayelsa_u).plot(ax=ax, color="black", linewidth=0.9)
dist.plot(ax=ax, color="#1f4e9c", markersize=14, zorder=3)
furthest5 = dist.nlargest(5, "dist_m")
furthest5.plot(ax=ax, facecolor="none", edgecolor="red", markersize=160, linewidth=1.6, zorder=4)

for _, r in lga_stats.iterrows():                       # LGA names
    p = r.geometry.representative_point()
    ax.annotate(r["LGA"], (p.x, p.y), ha="center", fontsize=7.5,
                bbox=dict(facecolor="white", edgecolor="none", alpha=0.6, pad=0.5))

xmin, ymin, xmax, ymax = bayelsa_u.total_bounds          # 20 km scale bar (metres, UTM 32N)
x0, y0 = xmin + 0.05 * (xmax - xmin), ymin + 0.04 * (ymax - ymin)
ax.plot([x0, x0 + 20000], [y0, y0], color="black", linewidth=4)
ax.text(x0 + 10000, y0 + 0.015 * (ymax - ymin), "20 km", ha="center", fontsize=9)
ax.annotate("", xy=(0.95, 0.94), xytext=(0.95, 0.85), xycoords="axes fraction",
            arrowprops=dict(facecolor="black", width=3, headwidth=10))
ax.text(0.95, 0.965, "N", transform=ax.transAxes, ha="center", va="bottom", fontsize=12, fontweight="bold")

ax.legend(handles=[Line2D([0], [0], color="black", lw=1.5, label="Major road (motorway, trunk, primary)"),
                   Line2D([0], [0], marker="o", color="w", markerfacecolor="#1f4e9c", markersize=6, label="Hospital or clinic (OSM)"),
                   Line2D([0], [0], marker="o", color="w", markerfacecolor="none", markeredgecolor="red", markersize=11, label="Five furthest from a major road"),
                   Patch(facecolor="white", edgecolor="grey", hatch="///", label="No facility mapped in OSM")],
          loc="lower right", fontsize=8, framealpha=0.95)
ax.set_title("Bayelsa State: hospitals and clinics within 5 km of a major road, by LGA", fontsize=12)
ax.set_axis_off()
fig.text(0.5, 0.01, "Data: © OpenStreetMap contributors (ODbL); LGA boundaries: geoBoundaries (CC BY 4.0). "
         "CRS: WGS 84 / UTM zone 32N (EPSG:32632). Straight-line distance.", ha="center", fontsize=7)
plt.tight_layout(rect=[0, 0.02, 1, 1])
plt.savefig("bayelsa_lga_choropleth.png", dpi=200)
plt.show()
