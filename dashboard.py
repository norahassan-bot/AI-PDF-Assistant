# ============================================================
# Interactive Data Dashboard using Plotly Dash
# Dataset: Gapminder (built into Plotly) — global development
# indicators across countries and years.
# ============================================================

import dash
from dash import dcc, html
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# ── 1. Load & clean dataset ─────────────────────────────────
df = px.data.gapminder()

# Latest year snapshot for static charts
df_2007 = df[df["year"] == 2007].copy()

# Continent aggregations for 2007
continent_agg = (
    df_2007.groupby("continent")
    .agg(total_pop=("pop", "sum"), avg_gdp=("gdpPercap", "mean"), avg_life=("lifeExp", "mean"))
    .reset_index()
)

# Global averages over time (for line chart)
world_trend = (
    df.groupby("year")
    .agg(avg_life=("lifeExp", "mean"), avg_gdp=("gdpPercap", "mean"))
    .reset_index()
)

# ── Color palette ────────────────────────────────────────────
PALETTE = px.colors.qualitative.Bold
BG       = "#0f1117"
CARD_BG  = "#181c27"
BORDER   = "#2a2f45"
TEXT     = "#e8eaf6"
ACCENT   = "#7c83fd"

CHART_LAYOUT = dict(
    paper_bgcolor=CARD_BG,
    plot_bgcolor=CARD_BG,
    font=dict(color=TEXT, family="'IBM Plex Sans', sans-serif"),
    margin=dict(l=40, r=20, t=50, b=40),
    title_font=dict(size=15, color=ACCENT),
)

# ── 2. Chart 1 — Bar Chart: Avg GDP per Continent (2007) ─────
bar_fig = px.bar(
    continent_agg,
    x="continent", y="avg_gdp",
    color="continent",
    color_discrete_sequence=PALETTE,
    title="Average GDP per Capita by Continent (2007)",
    labels={"avg_gdp": "Avg GDP per Capita (USD)", "continent": "Continent"},
)
bar_fig.update_layout(**CHART_LAYOUT)
bar_fig.update_traces(marker_line_width=0)

# ── 3. Chart 2 — Pie Chart: World Population Share (2007) ────
pie_fig = px.pie(
    continent_agg,
    names="continent", values="total_pop",
    color_discrete_sequence=PALETTE,
    title="World Population Share by Continent (2007)",
    hole=0.42,          # donut style
)
pie_fig.update_layout(**CHART_LAYOUT)
pie_fig.update_traces(textinfo="percent+label", pull=[0.04] * 5)

# ── 4. Chart 3 — Line Chart: Global Life Expectancy Trend ────
line_fig = go.Figure()
for continent in df["continent"].unique():
    c_trend = (
        df[df["continent"] == continent]
        .groupby("year")["lifeExp"].mean()
        .reset_index()
    )
    line_fig.add_trace(go.Scatter(
        x=c_trend["year"], y=c_trend["lifeExp"],
        mode="lines+markers",
        name=continent,
        line=dict(width=2.5),
    ))
line_fig.update_layout(
    **CHART_LAYOUT,
    title="Life Expectancy Over Time by Continent",
    xaxis_title="Year",
    yaxis_title="Avg Life Expectancy",
    legend=dict(bgcolor="rgba(0,0,0,0)"),
)

# ── 5. Chart 4 — Scatter Plot: GDP vs Life Expectancy (2007) ─
scatter_fig = px.scatter(
    df_2007,
    x="gdpPercap", y="lifeExp",
    size="pop", color="continent",
    hover_name="country",
    log_x=True,
    color_discrete_sequence=PALETTE,
    title="GDP per Capita vs Life Expectancy (2007)",
    labels={"gdpPercap": "GDP per Capita (log)", "lifeExp": "Life Expectancy"},
    size_max=55,
)
scatter_fig.update_layout(**CHART_LAYOUT)

# ── 6. Chart 5 — Histogram: Life Expectancy Distribution ─────
hist_fig = px.histogram(
    df_2007,
    x="lifeExp",
    nbins=25,
    color="continent",
    color_discrete_sequence=PALETTE,
    title="Distribution of Life Expectancy (2007)",
    labels={"lifeExp": "Life Expectancy", "count": "Number of Countries"},
    barmode="overlay",
    opacity=0.75,
)
hist_fig.update_layout(**CHART_LAYOUT, bargap=0.05)

# ── 7. Chart 6 — Box Plot: GDP Spread by Continent ───────────
box_fig = px.box(
    df_2007,
    x="continent", y="gdpPercap",
    color="continent",
    color_discrete_sequence=PALETTE,
    title="GDP per Capita Spread by Continent (2007)",
    labels={"gdpPercap": "GDP per Capita (USD)", "continent": "Continent"},
    points="all",       # show underlying data points
)
box_fig.update_layout(**CHART_LAYOUT)

# ── 8. Dash App Layout ────────────────────────────────────────
app = dash.Dash(__name__)
app.title = "Global Development Dashboard"

CARD = {
    "background": CARD_BG,
    "border": f"1px solid {BORDER}",
    "borderRadius": "12px",
    "padding": "4px",
    "boxShadow": "0 4px 24px rgba(0,0,0,0.4)",
}

app.layout = html.Div(
    style={
        "background": BG,
        "minHeight": "100vh",
        "fontFamily": "'IBM Plex Sans', sans-serif",
        "padding": "28px 32px",
    },
    children=[
        # ── Header ──────────────────────────────────────────
        html.Div([
            html.H1(
                "🌍 Global Development Dashboard",
                style={"color": ACCENT, "margin": "0 0 4px 0", "fontSize": "28px", "fontWeight": "700"},
            ),
            html.P(
                "Exploring the Gapminder dataset — population, GDP, and life expectancy across nations (1952–2007)",
                style={"color": "#8892b0", "margin": 0, "fontSize": "14px"},
            ),
        ], style={"marginBottom": "28px"}),

        # ── Row 1: Bar + Pie ─────────────────────────────────
        html.Div([
            html.Div(dcc.Graph(figure=bar_fig, config={"displayModeBar": False}),
                     style={**CARD, "flex": "1", "minWidth": "0"}),
            html.Div(dcc.Graph(figure=pie_fig, config={"displayModeBar": False}),
                     style={**CARD, "flex": "1", "minWidth": "0"}),
        ], style={"display": "flex", "gap": "20px", "marginBottom": "20px"}),

        # ── Row 2: Line + Scatter ────────────────────────────
        html.Div([
            html.Div(dcc.Graph(figure=line_fig, config={"displayModeBar": False}),
                     style={**CARD, "flex": "1", "minWidth": "0"}),
            html.Div(dcc.Graph(figure=scatter_fig, config={"displayModeBar": False}),
                     style={**CARD, "flex": "1", "minWidth": "0"}),
        ], style={"display": "flex", "gap": "20px", "marginBottom": "20px"}),

        # ── Row 3: Histogram + Box Plot ──────────────────────
        html.Div([
            html.Div(dcc.Graph(figure=hist_fig, config={"displayModeBar": False}),
                     style={**CARD, "flex": "1", "minWidth": "0"}),
            html.Div(dcc.Graph(figure=box_fig, config={"displayModeBar": False}),
                     style={**CARD, "flex": "1", "minWidth": "0"}),
        ], style={"display": "flex", "gap": "20px"}),

        # ── Footer ───────────────────────────────────────────
        html.P(
            "Data: Gapminder via Plotly Express  •  Built with Plotly Dash",
            style={"color": "#4a5068", "textAlign": "center", "marginTop": "28px", "fontSize": "12px"},
        ),
    ],
)

# ── 9. Run server ─────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, port=8050)
