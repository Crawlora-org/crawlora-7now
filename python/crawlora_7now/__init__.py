"""Typed 7NOW client for the Crawlora hosted API."""

from .platform import SevenNowClient, AsyncSevenNowClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = SevenNowClient
AsyncClient = AsyncSevenNowClient
__version__ = '0.1.0'
DISPLAY_NAME = '7NOW'
PLATFORM = '7now'
CONTRACT_REVISION = 'sha256:8332e9d93766deb6a106b9cb0781c26b0a582d55fb1d5ff090f6f8b780d911d8'

__all__ = [
    "SevenNowClient", "AsyncSevenNowClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
