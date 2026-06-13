"""Structural protocols for substituting fakes in place of JarvisSystem."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, List, Optional, Protocol

if TYPE_CHECKING:
    from jarvis2.core.config import JarvisConfig
    from jarvis2.core.events import EventBus
    from jarvis2.engine._stubs import InferenceEngine
    from jarvis2.security.capabilities import CapabilityPolicy
    from jarvis2.sessions.session import SessionStore
    from jarvis2.tools._stubs import BaseTool
    from jarvis2.tools.storage._stubs import MemoryBackend
    from jarvis2.traces.collector import TraceCollector
    from jarvis2.traces.store import TraceStore


class OrchestratorDeps(Protocol):
    """Minimum surface of JarvisSystem that QueryOrchestrator depends on.

    Tests can satisfy this with a lightweight class — no need to construct
    the full JarvisSystem dataclass or materialize every subsystem.
    """

    config: JarvisConfig
    bus: EventBus
    engine: InferenceEngine
    engine_key: str
    model: str
    agent_name: str
    tools: List[BaseTool]
    memory_backend: Optional[MemoryBackend]
    capability_policy: Optional[CapabilityPolicy]
    session_store: Optional[SessionStore]
    trace_store: Optional[TraceStore]
    trace_collector: Optional[TraceCollector]  # written by _run_agent

    # Optional attribute (getattr with default) — declared for type clarity.
    _skill_few_shot_examples: Any
