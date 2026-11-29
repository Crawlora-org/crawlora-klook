"""Typed Klook client for the Crawlora hosted API."""

from .platform import KlookClient, AsyncKlookClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = KlookClient
AsyncClient = AsyncKlookClient
__version__ = '0.2.0'
DISPLAY_NAME = 'Klook'
PLATFORM = 'klook'
CONTRACT_REVISION = 'sha256:1b7f978f9d44b2047ac145048be4654dd93b81e0d6252fd7341c9c5b11cb019d'

__all__ = [
    "KlookClient", "AsyncKlookClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
