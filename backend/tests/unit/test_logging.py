import logging

import pytest

from main import app, lifespan


async def test_lifespan_logs_startup(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.INFO, logger="main"):
        async with lifespan(app):
            pass
    assert "Application starting" in caplog.text
