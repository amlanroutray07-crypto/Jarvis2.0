"""External-framework subprocess backends (Hermes Agent, OpenClaw)."""

from jarvis2.evals.backends.external.hermes_agent import HermesBackend
from jarvis2.evals.backends.external.openclaw import OpenClawBackend

__all__ = ["HermesBackend", "OpenClawBackend"]
