import asyncio

import pytest

from berichtsheft_mcp import blok, server

OK = {"2026-W28": {"betrieb": [["Backlog gepflegt", "26h:45min"]], "themen": [], "schule": [["", "0h:00min"]]}}


def test_valid_plan():
    blok.validate_plan(OK)


@pytest.mark.parametrize("plan", [
    {"2026W28": {}},
    {"2026-W60": {}},
    {"2026-W28": {"urlaub": []}},
    {"2026-W28": {"betrieb": [["x", "26:45"]]}},
    {"2026-W28": {"betrieb": [["  ", "1h:00min"]]}},
    {"2026-W28": {"betrieb": [["nur text"]]}},
    {"2026-W28": {"betrieb": [[1, "1h:00min"]]}},
    {"2026-W28": {"betrieb": ["text"]}},
])
def test_invalid_plan(plan):
    with pytest.raises(ValueError):
        blok.validate_plan(plan)


def test_fill_week_checks_week_before_browser(monkeypatch):
    monkeypatch.setattr(blok, "fill_week", lambda *a: pytest.fail("Browser gestartet"))
    with pytest.raises(ValueError, match="Woche"):
        asyncio.run(server.fill_week("2026-W60", {}))
