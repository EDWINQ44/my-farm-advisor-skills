"""Build a portable, single-grower field dashboard from reviewed course outputs."""
import argparse
import base64
from html import escape
from pathlib import Path
from string import Template

import pandas as pd
import plotly.graph_objects as go
from plotly.offline import get_plotlyjs

HERE = Path(__file__).resolve().parent
EDA = HERE.parent
DEFAULT_INPUT = EDA / "eda-farm-comparison/examples/output"
CROPS = {"Corn": "#d89e38", "Soybeans": "#387354"}
GREEN = "#245c4b"


def inline_image(path):
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def read_grower(tables, name, code, key):
    data = pd.read_csv(tables / (name + ".csv"))
    data = data.loc[data.producer == code].copy()
    if data.empty or data.duplicated(key).any() or data[key].isna().any().any():
        raise ValueError(f"Missing or duplicate keys for {code} in {name}")
    return data


def chart(fig, height):
    fig.update_layout(height=height, margin=dict(l=60, r=22, t=20, b=48),
                      paper_bgcolor="white", plot_bgcolor="white",
                      font=dict(family="Arial, sans-serif", color="#223c34", size=13),
                      legend=dict(orientation="h", y=1.12))
    fig.update_xaxes(gridcolor="#e8ede8")
    fig.update_yaxes(gridcolor="#e8ede8")
    return fig.to_html(full_html=False, include_plotlyjs=False,
                       config={"displayModeBar": False, "responsive": True})


def build(inputs, producer):
    tables = inputs / "tables"
    fields = read_grower(tables, "t_a_field_areas", producer, ["field_id"])
    membership = read_grower(tables, "t_b_climate_units", producer, ["field_id"])
    crops = read_grower(tables, "t_c_cdl_dominant", producer, ["field_id", "year"])
    weather = read_grower(tables, "t_b_growing_season", producer, ["climate_unit", "year"])
    fields = fields.sort_values("area_ha", ascending=False)
    field_ids = fields.field_id.tolist()
    years = sorted(crops.year.unique())
    matrix = crops.pivot(index="field_id", columns="year", values="dominant_crop")
    if set(matrix.index) != set(field_ids) or set(membership.field_id) != set(field_ids):
        raise ValueError("Crop, climate membership and field inventories must agree.")
    matrix = matrix.loc[field_ids, years]
    expected = {(u, y) for u in membership.climate_unit.unique() for y in years}
    if set(zip(weather.climate_unit, weather.year)) != expected:
        raise ValueError("Growing-season weather coverage differs from field records.")
    if (weather.days != 183).any() or weather[['precip_mm','tmean_c']].isna().any().any():
        raise ValueError("Climate series must cover April–September for every climate unit.")
    if matrix.isna().any().any() or crops.coverage_pct.isna().any():
        raise ValueError("Incomplete annual crop history.")
    changes, eligible = {}, {}
    for field, row in matrix.iterrows():
        pairs = [(row[a], row[b]) for a, b in zip(years, years[1:])
                 if b == a + 1 and row[a] in CROPS and row[b] in CROPS]
        changes[field] = sum(a != b for a, b in pairs)
        eligible[field] = len(pairs)
    denom = sum(eligible.values())
    if not denom:
        raise ValueError("No eligible consecutive corn/soybean years.")
    rate = 100 * sum(changes.values()) / denom
    rates = {field: changes[field] / n for field,n in eligible.items() if n}
    lowest = [field for field,value in rates.items() if value == min(rates.values())]
    fields_by_unit = membership.groupby("climate_unit").field_id.apply(lambda v: ", ".join(v))
    area = go.Figure(go.Bar(x=fields.area_ha, y=field_ids, orientation="h",
                            marker_color=GREEN, hovertemplate="%{y} · %{x:.2f} ha<extra></extra>"))
    area.update_yaxes(autorange="reversed", type="category")
    area.update_xaxes(title="Field area (ha)", rangemode="tozero")
    crop_code = matrix.apply(lambda col: col.map({"Corn":0,"Soybeans":1}).fillna(2))
    colors = ["#d89e38","#387354","#88948e"]
    palette = [[i/3, color] for i, color in enumerate(colors)]
    scale = [stop for (a,color) in palette for stop in ([a,color],[a+1/3,color])]
    grid = go.Figure(go.Heatmap(x=[str(y) for y in years], y=field_ids,
        z=crop_code.values.tolist(), text=matrix.values.tolist(), zmin=-0.5, zmax=2.5,
        colorscale=scale, showscale=False, xgap=3, ygap=3,
        hovertemplate="%{y} · %{x}<br>%{text}<extra></extra>"))
    grid.update_yaxes(autorange="reversed", type="category")
    grid.update_xaxes(type="category")
    rain = go.Figure()
    for i,(unit,group) in enumerate(weather.groupby("climate_unit")):
        group = group.sort_values("year")
        rain.add_scatter(x=group.year, y=group.precip_mm, mode="lines+markers", name=unit,
            line=dict(width=3, color=[GREEN,"#b36434","#396c91"][i%3]),
            marker=dict(size=8), customdata=group.tmean_c,
            hovertemplate="%{x} · %{y:.1f} mm<br>Mean air temperature %{customdata:.1f} °C<extra>%{fullData.name}</extra>")
    rain.update_xaxes(tickmode="array", tickvals=years)
    rain.update_yaxes(title="Apr–Sep precipitation (mm)", rangemode="tozero")
    minrow, maxrow = weather.loc[weather.precip_mm.idxmin()], weather.loc[weather.precip_mm.idxmax()]
    crop_lines = ". ".join(f"{escape(f)} switched in {changes[f]} of {eligible[f]} eligible pairs" for f in lowest)
    evidence = []
    for field in field_ids:
        for y in years:
            path = EDA / "field-season-storyline/figures" / f"{field}-{y}.png"
            if path.is_file():
                evidence.append((field,int(y),path))
    imagery = ""
    if evidence:
        options = "".join(f'<option value="{i}">{escape(f)} · {y}</option>'
                          for i,(f,y,_) in enumerate(evidence))
        images = "".join(f'<img class="season" {"" if i == 0 else "hidden"} alt="Reviewed weather and NDVI panels for {escape(f)}, {y}" src="{inline_image(p)}">'
                         for i,(f,y,p) in enumerate(evidence))
        imagery = f'<section><h2>Satellite evidence</h2><p>Each dot represents a usable Sentinel-2 field median. Cloud cover and acquisition gaps limit the timing of peak greenness. A missing scene gives no evidence of crop stress.</p><label>Field and year <select id="season">{options}</select></label>{images}</section>'
    return Template((HERE/"dashboard.html.tpl").read_text()).substitute(
        library=get_plotlyjs(), county=escape(str(fields.county.iloc[0])), state=escape(str(fields.state.iloc[0])),
        period=f"{years[0]}–{years[-1]}", count=len(fields), hectares=f"{fields.area_ha.sum():,.0f}",
        rate=f"{rate:.1f}", switches=sum(changes.values()), pairs=denom, low=escape(", ".join(lowest)),
        detail=crop_lines, crop=chart(grid,350), area=chart(area,350), weather=chart(rain,315),
        dry=f"{minrow.precip_mm:.1f} mm in {minrow.climate_unit} ({int(minrow.year)})",
        wet=f"{maxrow.precip_mm:.1f} mm in {maxrow.climate_unit} ({int(maxrow.year)})",
        membership=" · ".join(f"<b>{escape(u)}</b> {escape(v)}" for u,v in fields_by_unit.items()),
        map=inline_image(inputs/"figures/fig_d_field_map_three_panels.png"),
        coverage=f"{crops.coverage_pct.min():.2f}", imagery=imagery)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--producer", required=True, help="Producer code from the Assignment 2 tables")
    parser.add_argument("--inputs", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    page = build(args.inputs, args.producer)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(page, encoding="utf-8")
