# MarketPulse (`esilv-marketpulse-g04-t06`)

Interactive financial dashboard comparing **Visa (V)**, **Mastercard (MA)** and the **S&P 500 (^GSPC)** across multiple time horizons.

Built with **Python 3.12**, **Dash** and **Plotly** as part of the ESILV IF4 coursework.

## Features

- Downloads historical closing prices from **Yahoo Finance** (`yfinance`).
- Aligns trading dates across all three instruments.
- Interactive period selector: **1 month**, **3 months**, **6 months**, and **1 year**.
- Computes and displays key metrics:
  - Cumulative performance over the selected period
  - Spread versus the S&P 500 benchmark (percentage points)
  - Annualized volatility
  - Maximum drawdown
- Rebased **base-100 performance comparison** chart.
- Handles network and data loading errors gracefully without crashing the server.

## Project Structure

```text
.
├── .github/workflows/ci.yml   # GitHub Actions CI (Ruff lint/format + offline pytest)
├── docs/PROJECT_SCOPE.md      # Project scope and specifications
├── scripts/
│   ├── setup.sh               # Creates .venv (Python 3.12) and installs dependencies
│   └── run.sh                 # Activates .venv and launches the dashboard
├── src/
│   ├── main.py                # Application entry point
│   ├── data/
│   │   ├── instruments.py     # Ticker definitions (V, MA, ^GSPC)
│   │   └── yahoo_provider.py  # Yahoo Finance data loader
│   ├── analytics/
│   │   ├── alignment.py       # Trading date alignment
│   │   ├── performance.py     # Period slicing and returns calculation
│   │   └── risk.py            # Volatility and maximum drawdown
│   └── app/
│       ├── assets/style.css   # Dashboard styling
│       ├── callbacks.py       # Dash callbacks and caching
│       ├── charts.py          # Plotly figures
│       ├── dashboard.py       # Dash app factory (create_app)
│       └── layout.py          # UI layout and metric cards
├── tests/                     # Unit and offline integration tests
├── pyproject.toml             # pytest and Ruff configuration
└── requirements.txt           # Python dependencies
```

## Getting Started (Linux / Codespaces)

### Prerequisites

- Linux environment (or GitHub Codespaces)
- **Python 3.12** (with `venv` support, e.g. `python3.12-venv` on Debian/Ubuntu)
- Internet access when launching the app to fetch market data from Yahoo Finance

### Installation

```bash
./scripts/setup.sh
```

This creates a virtual environment in `.venv` and installs all packages listed in `requirements.txt`.

### Run the Dashboard

```bash
./scripts/run.sh
```

Then open `http://127.0.0.1:8050/` in your browser (or use the forwarded port **8050** in Codespaces).

## Tests & Code Quality

All automated tests run **offline** (no Yahoo Finance dependency).

```bash
# Run the test suite
.venv/bin/python -m pytest -q

# Check linting
.venv/bin/ruff check .

# Check formatting
.venv/bin/ruff format --check .
```

## Continuous Integration

Every push and pull request targeting `main` triggers the GitHub Actions workflow (`.github/workflows/ci.yml`) on `ubuntu-latest` with Python 3.12:

- **`lint` job**: runs `ruff check .` and `ruff format --check .`.
- **`test` job**: runs `pytest -q` offline.

## Team IF4 - T06

- Hugo Bouf
- Virgile Regnier
- Raphaël Lauret
- Mehdi Tazi

## Documentation

- [Project scope](docs/PROJECT_SCOPE.md)