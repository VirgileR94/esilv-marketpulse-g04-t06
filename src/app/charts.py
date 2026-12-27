import plotly.graph_objects as go

from analytics.performance import base_100
from data.instruments import INSTRUMENTS

# These three colors stay distinguishable for color-blind users
COLORS = {"V": "#257de0", "MA": "#f47230", "SP500": "#00b894"}

TEXT_COLOR = "#52606d"
GRID_COLOR = "#e4e7eb"
FONT = "Inter, Segoe UI, Helvetica, Arial, sans-serif"


def create_performance_chart(prices):
    """Compare V, MA and SP500 in base 100 from their aligned prices."""
    performance = base_100(prices)
    figure = go.Figure()

    for ticker, instrument in INSTRUMENTS.items():
        figure.add_trace(
            go.Scatter(
                x=performance.index,
                y=performance[ticker],
                name=instrument["name"],
                mode="lines",
                line={"color": COLORS[ticker], "width": 2},
                hovertemplate="%{y:.2f}",
            )
        )

    # Starting level: above this line, the instrument has gained value
    figure.add_hline(y=100, line={"color": TEXT_COLOR, "width": 1, "dash": "dot"})

    figure.update_xaxes(
        title="Date",
        hoverformat="%d %b %Y",
        gridcolor=GRID_COLOR,
        showgrid=False,
    )
    figure.update_yaxes(title="Performance (base 100)", gridcolor=GRID_COLOR)
    figure.update_layout(
        template="plotly_white",
        font={"family": FONT, "color": TEXT_COLOR, "size": 13},
        hovermode="x unified",
        legend={"orientation": "h", "x": 0, "y": 1.02, "yanchor": "bottom"},
        margin={"l": 60, "r": 20, "t": 40, "b": 50},
    )

    return figure
