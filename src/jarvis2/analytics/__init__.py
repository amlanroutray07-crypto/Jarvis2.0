"""External anonymous usage analytics.

Sends anonymized events to PostHog so the Jarvis2 team can measure
setup success, retention, feature usage, and churn — without ever
collecting chat content, prompts, file paths, emails, IPs, or hardware
identifiers.

Distinct from :mod:`jarvis2.telemetry`, which stores local FLOPs and
energy metrics in a SQLite DB and never leaves the machine.

Disable: set ``[analytics] enabled = false`` in ``~/.jarvis2/config.toml``.
"""

from jarvis2.analytics.aggregator import SessionAggregator
from jarvis2.analytics.bridge import EventBridge
from jarvis2.analytics.client import AnalyticsClient
from jarvis2.analytics.identity import (
    get_or_create_anon_id,
    is_analytics_enabled,
    reset_anon_id,
)
from jarvis2.analytics.redaction import hash_id, redact

__all__ = [
    "AnalyticsClient",
    "EventBridge",
    "SessionAggregator",
    "get_or_create_anon_id",
    "is_analytics_enabled",
    "reset_anon_id",
    "redact",
    "hash_id",
]
