"""Learning primitive -- router policies, reward functions, learning."""

from __future__ import annotations

from jarvis2.learning._stubs import (
    QueryAnalyzer,
    RewardFunction,
    RouterPolicy,
    RoutingContext,
)
from jarvis2.learning.agents.agent_evolver import AgentConfigEvolver
from jarvis2.learning.learning_orchestrator import LearningOrchestrator
from jarvis2.learning.optimize.llm_optimizer import LLMOptimizer
from jarvis2.learning.optimize.optimizer import OptimizationEngine
from jarvis2.learning.optimize.store import OptimizationStore
from jarvis2.learning.routing.complexity import (
    ComplexityQueryAnalyzer,
    score_complexity,
)
from jarvis2.learning.routing.heuristic_reward import HeuristicRewardFunction
from jarvis2.learning.routing.router import (
    HeuristicRouter,
    build_routing_context,
)
from jarvis2.learning.training.data import TrainingDataMiner
from jarvis2.learning.training.lora import HAS_TORCH, LoRATrainer, LoRATrainingConfig


def ensure_registered() -> None:
    """Ensure all learning policies are registered in RouterPolicyRegistry."""
    from jarvis2.learning.routing.heuristic_policy import (
        ensure_registered as _reg_heuristic,
    )

    _reg_heuristic()

    from jarvis2.learning.routing.learned_router import (
        ensure_registered as _reg_learned,
    )

    _reg_learned()

    # Intelligence training (optional deps)
    try:
        import jarvis2.learning.intelligence  # noqa: F401
    except ImportError:
        pass

    # Orchestrator-specific training (optional deps)
    try:
        import jarvis2.learning.intelligence.orchestrator  # noqa: F401
    except ImportError:
        pass

    # Agent optimizers (optional deps)
    try:
        import jarvis2.learning.agents.dspy_optimizer  # noqa: F401
    except ImportError:
        pass
    try:
        import jarvis2.learning.agents.gepa_optimizer  # noqa: F401
    except ImportError:
        pass
    try:
        import jarvis2.learning.agents.ace_optimizer  # noqa: F401
    except ImportError:
        pass


__all__ = [
    "AgentConfigEvolver",
    "ComplexityQueryAnalyzer",
    "HAS_TORCH",
    "HeuristicRewardFunction",
    "HeuristicRouter",
    "LLMOptimizer",
    "LearningOrchestrator",
    "LoRATrainer",
    "LoRATrainingConfig",
    "OptimizationEngine",
    "OptimizationStore",
    "QueryAnalyzer",
    "RewardFunction",
    "RouterPolicy",
    "RoutingContext",
    "TrainingDataMiner",
    "build_routing_context",
    "ensure_registered",
    "score_complexity",
]
