from dash import Dash, dcc, html
import plotly.graph_objects as go

from main import build_market_snapshot

app = Dash(__name__)

# Le snapshot est construit une seule fois, aucun calcul ici
snapshot = build_market_snapshot()

provider = snapshot["provider"]
access_mode = snapshot["access_mode"]
lookback = snapshot["lookback"]
interval = snapshot["interval"]

instrument = snapshot["instrument"]
benchmark = snapshot["benchmark"]

instrument_return = snapshot["instrument_return"]
benchmark_return = snapshot["benchmark_return"]
relative_performance = snapshot["relative_performance"]

instrument_base_100 = snapshot["instrument_base_100"]
benchmark_base_100 = snapshot["benchmark_base_100"]

# Styles (presentation uniquement)
PAGE_STYLE = {
    "fontFamily": "Segoe UI, Arial, sans-serif",
    "backgroundColor": "#f4f6f8",
    "minHeight": "100vh",
    "padding": "32px",
    "color": "#1f2933",
}

CARD_STYLE = {
    "backgroundColor": "white",
    "borderRadius": "8px",
    "padding": "16px 24px",
    "boxShadow": "0 1px 3px rgba(0, 0, 0, 0.12)",
    "flex": "1",
    "minWidth": "220px",
}

ROW_STYLE = {
    "display": "flex",
    "gap": "16px",
    "flexWrap": "wrap",
    "marginBottom": "24px",
}

GREEN = "#15803d"
RED = "#b91c1c"


def context_card(label, value):
    return html.Div(
        [
            html.Div(
                label,
                style={"fontSize": "12px", "color": "#6b7280", "textTransform": "uppercase"},
            ),
            html.Div(value, style={"fontSize": "16px", "fontWeight": "600", "marginTop": "4px"}),
        ],
        style=CARD_STYLE,
    )


def indicator_card(title, text, number):
    color = GREEN if number >= 0 else RED
    return html.Div(
        [
            html.Div(title, style={"fontSize": "14px", "color": "#6b7280"}),
            html.Div(
                text,
                style={"fontSize": "32px", "fontWeight": "700", "color": color, "marginTop": "8px"},
            ),
        ],
        style=CARD_STYLE,
    )


# Bloc de contexte
context = html.Div(
    [
        context_card("Provider", provider),
        context_card("Access mode", access_mode),
        context_card("Instrument", f"{instrument['ticker']} - {instrument['name']}"),
        context_card("Benchmark", f"{benchmark['ticker']} - {benchmark['name']}"),
        context_card("Lookback", lookback),
        context_card("Interval", interval),
    ],
    style=ROW_STYLE,
)

# Trois indicateurs (le formatage est local, les valeurs viennent du snapshot)
performance = html.Div(
    [
        indicator_card("Instrument Return", f"{instrument_return:+.2f}%", instrument_return),
        indicator_card("Benchmark Return", f"{benchmark_return:+.2f}%", benchmark_return),
        indicator_card("Relative Performance", f"{relative_performance:+.2f} pts", relative_performance),
    ],
    style=ROW_STYLE,
)

# Graphique base 100 avec les deux series
figure = go.Figure()

figure.add_trace(
    go.Scatter(
        x=[row["date"] for row in instrument_base_100],
        y=[row["value"] for row in instrument_base_100],
        mode="lines",
        name=instrument["ticker"],
        line={"color": "#2563eb", "width": 3},
    )
)

figure.add_trace(
    go.Scatter(
        x=[row["date"] for row in benchmark_base_100],
        y=[row["value"] for row in benchmark_base_100],
        mode="lines",
        name=benchmark["ticker"],
        line={"color": "#f59e0b", "width": 3},
    )
)

figure.update_layout(
    title="Instrument vs Benchmark - Base 100",
    xaxis_title="Date",
    yaxis_title="Base 100",
    template="plotly_white",
    hovermode="x unified",
    legend={"orientation": "h", "y": 1.1},
    margin={"l": 40, "r": 20, "t": 80, "b": 40},
)

# Mise en page finale
app.layout = html.Div(
    [
        html.H1("MarketPulse", style={"marginTop": "0"}),
        html.P(
            "Instrument vs Benchmark market comparison",
            style={"color": "#6b7280", "marginBottom": "24px"},
        ),
        context,
        performance,
        html.Div(
            dcc.Graph(figure=figure),
            style={
                "backgroundColor": "white",
                "borderRadius": "8px",
                "padding": "16px",
                "boxShadow": "0 1px 3px rgba(0, 0, 0, 0.12)",
            },
        ),
    ],
    style=PAGE_STYLE,
)

if __name__ == "__main__":
    app.run(debug=False)