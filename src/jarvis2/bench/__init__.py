"""Benchmarking framework for Jarvis2 inference engines."""

from __future__ import annotations

from jarvis2.bench._stubs import BaseBenchmark, BenchmarkResult, BenchmarkSuite
from jarvis2.core.registry import BenchmarkRegistry


def ensure_registered() -> None:
    """Ensure all benchmark implementations are registered."""
    from jarvis2.bench.energy import ensure_registered as _reg_energy
    from jarvis2.bench.latency import ensure_registered as _reg_latency
    from jarvis2.bench.throughput import ensure_registered as _reg_throughput

    _reg_latency()
    _reg_throughput()
    _reg_energy()


# Trigger registration on import
ensure_registered()

__all__ = [
    "BaseBenchmark",
    "BenchmarkRegistry",
    "BenchmarkResult",
    "BenchmarkSuite",
    "ensure_registered",
]
