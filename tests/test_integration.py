import importlib
from pathlib import Path

import pandas as pd

from app.dashboard import create_app
from app.layout import PERIODS

ROOT_DIR = Path(__file__).resolve().parent.parent


def make_fake_prices(days=262):
    dates = pd.bdate_range(end="2025-12-31", periods=days, name="date")
    return pd.DataFrame(
        {
            "V": [300.0 + day for day in range(days)],
            "MA": [500.0 + day for day in range(days)],
            "SP500": [6000.0 + day for day in range(days)],
        },
        index=dates,
    )


def update_dashboard(app, period):
    return app.server.test_client().post(
        "/_dash-update-component",
        json={
            "output": "results.children",
            "outputs": {"id": "results", "property": "children"},
            "inputs": [{"id": "period", "property": "value", "value": period}],
            "changedPropIds": ["period.value"],
        },
    )


def test_importing_main_exposes_create_app():
    main_module = importlib.import_module("main")
    assert main_module.create_app is create_app


def test_app_runs_offline_and_loads_prices_once():
    calls = 0

    def fake_loader():
        nonlocal calls
        calls += 1
        return make_fake_prices()

    app = create_app(load_prices=fake_loader)
    home = app.server.test_client().get("/")
    assert home.status_code == 200

    for period in PERIODS:
        response = update_dashboard(app, period)
        assert response.status_code == 200
        assert "Performance comparison" in response.get_data(as_text=True)

    assert calls == 1


def test_app_handles_download_error_without_crashing():
    def failing_loader():
        raise ConnectionError("offline")

    app = create_app(load_prices=failing_loader)
    response = update_dashboard(app, "1Y")

    assert response.status_code == 200
    body = response.get_data(as_text=True)
    assert "could not be loaded from Yahoo Finance" in body


def test_linux_scripts_exist_and_are_executable():
    for script_name in ("setup.sh", "run.sh"):
        script = ROOT_DIR / "scripts" / script_name
        assert script.is_file()
        assert script.stat().st_mode & 0o111
