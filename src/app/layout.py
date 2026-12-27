from dash import dcc, html

from analytics.performance import (
    BENCHMARK,
    relative_performance,
    total_performance,
)
from analytics.risk import annualized_volatility, max_drawdown
from app.charts import COLORS, create_performance_chart
from data.instruments import INSTRUMENTS

SOURCE = "Yahoo Finance"


def format_percent(value):
    """Display a decimal value in percent: 0.05 becomes +5.00%."""
    return f"{value:+.2%}"


def format_points(value):
    """Display a difference already expressed in percentage points."""
    return f"{value:+.2f} pp"


def format_date(date):
    return f"{date:%d %b %Y}"


def create_indicator(label, value):
    return html.Div([html.Dt(label), html.Dd(value)], className="indicator")


def create_card(ticker, performance, volatility, drawdown, relative):
    """Indicators of one instrument over the displayed dates."""
    instrument = INSTRUMENTS[ticker]

    # The benchmark can't be compared with itself
    if ticker == BENCHMARK:
        relative_text = "Benchmark"
    else:
        relative_text = format_points(relative[ticker])

    # Stocks are quoted in a currency and the index in points
    unit = instrument.get("currency") or instrument["unit"]

    return html.Article(
        [
            html.H2(instrument["name"]),
            html.P(f"{instrument['symbol']} · quoted in {unit}", className="symbol"),
            html.P(format_percent(performance[ticker]), className="performance"),
            html.P("Performance over the period", className="caption"),
            html.Dl(
                [
                    create_indicator("vs S&P 500", relative_text),
                    create_indicator(
                        "Annualized volatility", f"{volatility[ticker]:.2%}"
                    ),
                    create_indicator(
                        "Maximum drawdown", format_percent(drawdown[ticker])
                    ),
                ]
            ),
        ],
        className="card",
        style={"borderTopColor": COLORS[ticker]},
    )


def create_results(prices):
    """Dates, indicators and chart calculated from the given aligned prices."""
    performance = total_performance(prices)
    volatility = annualized_volatility(prices)
    drawdown = max_drawdown(prices)
    relative = relative_performance(prices)

    start_date = format_date(prices.index[0])
    end_date = format_date(prices.index[-1])

    return [
        html.P(
            f"From {start_date} to {end_date} · {len(prices)} trading days",
            className="dates",
        ),
        html.Section(
            [
                create_card(ticker, performance, volatility, drawdown, relative)
                for ticker in INSTRUMENTS
            ],
            className="cards",
        ),
        html.Section(
            [
                html.H2("Performance comparison"),
                html.P(
                    f"Closing prices rebased to 100 on {start_date}",
                    className="caption",
                ),
                html.Div(
                    dcc.Graph(
                        figure=create_performance_chart(prices),
                        config={"displaylogo": False, "responsive": True},
                        style={"height": "100%"},
                    ),
                    className="chart",
                ),
            ],
            className="panel",
        ),
    ]


def create_message(text):
    """Message displayed instead of the results when there is a problem."""
    return html.Div(
        [html.H2("Data unavailable"), html.P(text)],
        className="message",
        role="alert",
    )


def create_layout(content):
    """Whole page: header, content and notes about the data."""
    return html.Main(
        [
            html.Header(
                [
                    html.H1("MarketPulse"),
                    html.P(
                        "Visa and Mastercard compared with the S&P 500",
                        className="subtitle",
                    ),
                ]
            ),
            html.Div(content, id="results"),
            html.Footer(
                [
                    html.P(
                        f"Source: {SOURCE}. Daily closing prices adjusted for "
                        "stock splits, dividends excluded. Only dates available "
                        "for the three instruments are kept."
                    ),
                    html.P(
                        "pp: percentage points. Volatility is annualized using "
                        "252 trading days. Past performance does not predict "
                        "future performance."
                    ),
                ]
            ),
        ],
        className="page",
    )
