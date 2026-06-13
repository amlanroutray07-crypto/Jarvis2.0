"""Data source connectors for Deep Research."""

from jarvis2.connectors._stubs import (
    Attachment,
    BaseConnector,
    Document,
    SyncStatus,
)
from jarvis2.connectors.store import KnowledgeStore

__all__ = ["Attachment", "BaseConnector", "Document", "KnowledgeStore", "SyncStatus"]

# Auto-register built-in connectors
import jarvis2.connectors.obsidian  # noqa: F401

try:
    import jarvis2.connectors.gmail  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.gmail_imap  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.gdrive  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import jarvis2.connectors.notion  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.granola  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.gcontacts  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.imessage  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.apple_notes  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.apple_music  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.apple_contacts  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.slack_connector  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.outlook  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.gcalendar  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.dropbox  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import jarvis2.connectors.whatsapp  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.oura  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.apple_health  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.strava  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.spotify  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.google_tasks  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.weather  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.github_notifications  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.hackernews  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.connectors.news_rss  # noqa: F401
except ImportError:
    pass
