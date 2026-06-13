"""Wire the existing HeuristicRouter into the RouterPolicyRegistry."""

from __future__ import annotations

from jarvis2.core.registry import RouterPolicyRegistry
from jarvis2.learning.routing.router import HeuristicRouter


def ensure_registered() -> None:
    """Register HeuristicRouter if not already present."""
    if not RouterPolicyRegistry.contains("heuristic"):
        RouterPolicyRegistry.register_value("heuristic", HeuristicRouter)


ensure_registered()
