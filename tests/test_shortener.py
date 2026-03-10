import pytest
from unittest.mock import AsyncMock

from app import service
from app.models import URLModel


@pytest.mark.asyncio
async def test_create_short_url():
    session = AsyncMock()

    url = "https://example.com"

    result = await service.create_short_url(session, url)

    assert isinstance(result, URLModel)
    assert result.original_url == url

    session.add.assert_called_once()
    session.commit.assert_called_once()


@pytest.mark.asyncio
async def test_increment_click():
    session = AsyncMock()

    url = URLModel(short_id="abc123", original_url="https://example.com", clicks=0)

    await service.increment_click(session, url)

    assert url.clicks == 1
    session.commit.assert_called_once()
