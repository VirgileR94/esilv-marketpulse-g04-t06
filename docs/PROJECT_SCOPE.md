# MarketPulse - Project Scope

## 1. Team

Group: IF4 - T06
Project start: December 20, 2026
Team contact: Hugo Bouf

| Member | Main responsibility | Reviewer |
|---|---|---|
| Hugo Bouf | Project setup and data collection | Virgile Regnier |
| Virgile Regnier | Financial calculations | Raphaël Lauret |
| Raphaël Lauret | Dashboard and visualization | Mehdi Tazi |
| Mehdi Tazi | Integration, CI and documentation | Hugo Bouf |

## 2. Project objectives

We want to compare the stock market performance of Visa and Mastercard
over the last 12 months and see how both companies performed compared
with the S&P 500.

Both companies operate in the payment industry and have similar business
models, which makes the comparison relevant.

Our main question is:

Which company offered the best balance between return and risk over
the last year, and did either of them outperform the S&P 500?

The application is intended for investors and students interested in
comparing financial assets.

## 3. Financial instruments

| Name | Yahoo Finance ticker | Market | Role |
|---|---|---|---|
| Visa | V | NYSE | Stock A |
| Mastercard | MA | NYSE | Stock B |
| S&P 500 | ^GSPC | US market | Benchmark |

We chose the S&P 500 because both companies are part of this index.
It allows us to compare their performance with the broader US market.

## 4. Data collection

We will use Yahoo Finance through the yfinance Python library.

- Historical period: 1 year
- Frequency: Daily
- Stock currency: USD
- Benchmark unit: Index points
- Price field: Closing price

We will use closing prices adjusted for stock splits and exclude
dividends to keep the comparison consistent with the S&P 500 price index.

Only dates available for all three assets will be kept.
Weekends and market holidays will be excluded.

Missing prices will not be replaced with artificial values.
If there is not enough data, the application will display an error message.

## 5. Financial indicators

We will calculate the following indicators for the three assets:

- Daily returns
- Cumulative performance
- Base 100 performance
- Annualized volatility
- Maximum drawdown

We will also calculate the difference between each stock's performance
and the S&P 500 performance, expressed in percentage points.

The base 100 chart will allow us to compare the three assets despite
their different initial prices.

Annualized volatility will be calculated using 252 trading days per year.

## 6. Dashboard

The dashboard will be built using Dash and Plotly.

It will contain:

- A graph comparing the three assets in base 100.
- The performance of each asset over the selected period.
- The annualized volatility and maximum drawdown.
- The relative performance of Visa and Mastercard against the S&P 500.
- A period selector with 1 month, 3 months, 6 months and 1 year.

The graph and indicators will update when the user changes the period.

The dashboard will also display the data source, the selected dates
and an error message if the data is unavailable.

## 7. Project structure

- src/data/ : data collection and cleaning
- src/analytics/ : financial calculations
- src/app/ : dashboard and visualization
- tests/ : automated tests
- scripts/ : installation and execution scripts
- docs/ : project documentation
- .github/workflows/ : GitHub Actions

## 8. GitHub organization

Each task will be described in a GitHub Issue and assigned to a team member.

We will create a separate branch for each task and open a Pull Request
when the work is ready.

Another team member will review the changes before merging them into main.

The project backlog is available in the repository's Issues tab.

## 9. Installation and testing

The application will run on Python 3.12 using Linux or GitHub Codespaces.

The planned commands are:

- python -m pip install -r requirements.txt
- python src/main.py
- pytest -q
- ruff check .
- ruff format --check .

Tests will use local sample data so they can run without an internet
connection or access to Yahoo Finance.

GitHub Actions will automatically check the code quality and run
the tests on Pull Requests.

## 10. Limitations

The application depends on Yahoo Finance availability.

Our analysis is based on historical prices and does not predict
future performance.

Trading fees, taxes and dividends are excluded from the comparison.

Bloomberg integration and online deployment are outside the scope
of this project.