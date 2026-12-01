"""Card resource: Lovelace resources in YAML mode."""
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock

from homeassistant.components.lovelace.const import LOVELACE_DATA
from homeassistant.components.lovelace.resources import ResourceYAMLCollection
from homeassistant.core import HomeAssistant
import pytest

from custom_components.notification_history import frontend


async def _register(hass: HomeAssistant, items: list[dict]) -> None:
    hass.http = MagicMock(async_register_static_paths=AsyncMock())
    hass.data[LOVELACE_DATA] = SimpleNamespace(resources=ResourceYAMLCollection(items))
    await frontend.async_register_frontend(hass)


async def test_yaml_mode_without_the_card_warns(hass: HomeAssistant, caplog: pytest.LogCaptureFixture) -> None:
    await _register(hass, [{"url": "/local/other-card.js", "type": "module"}])
    assert "YAML mode and the card is not in them" in caplog.text
    assert "- url: /notification_history/notification-history-card.js'" in caplog.text
    assert "?v=" not in caplog.text


@pytest.mark.parametrize(
    "url",
    [
        "/notification_history/notification-history-card.js",
        "/notification_history/notification-history-card.js?v=0.7.0",
    ],
)
async def test_yaml_mode_with_the_card_is_quiet(hass: HomeAssistant, caplog: pytest.LogCaptureFixture, url: str) -> None:
    await _register(hass, [{"url": url, "type": "module"}])
    assert "YAML mode" not in caplog.text
