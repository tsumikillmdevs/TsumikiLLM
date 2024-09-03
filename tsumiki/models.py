from dataclasses import dataclass
from enum import Enum


class StackVerdict(str, Enum):
    TOWER     = "TOWER"
    FORTRESS  = "FORTRESS"
    STRUCTURE = "STRUCTURE"
    SCAFFOLD  = "SCAFFOLD"
    RUBBLE    = "RUBBLE"
    DUST      = "DUST"


@dataclass
class StackProfile:
    token_address: str
    momentum_1h: float
    momentum_4h: float
    momentum_24h: float
    volume_growth_ratio: float
    holder_stack_rate: float      # new holders / existing per hour
    wallet_concentration: float   # pct held by top 10
    buy_pressure_index: float     # 0.0–1.0 buy/sell ratio
    liquidity_depth_score: float  # 0–100 normalized
    social_stack_score: float     # 0–100 aggregated social signal
    dev_commitment_score: float   # 0–100 dev activity score
    chain_age_days: int
    stack_consistency: float      # 0.0–1.0 cross-window alignment


@dataclass
class StackMetrics:
    block_velocity: float    # weight 0.25 — momentum stacking speed
    stack_depth: float       # weight 0.25 — active signal layers
    foundation_strength: float  # weight 0.20 — base fundamentals
    signal_coherence: float  # weight 0.20 — signals pointing same direction
    momentum_arc: float      # weight 0.10 — trajectory shape

    WEIGHTS: dict = None

    def __post_init__(self):
        object.__setattr__(self, "WEIGHTS", {
            "block_velocity":      0.25,
            "stack_depth":         0.25,
            "foundation_strength": 0.20,
            "signal_coherence":    0.20,
            "momentum_arc":        0.10,
        })

    def weighted_score(self) -> float:
        return (
            self.block_velocity      * 0.25 +
            self.stack_depth         * 0.25 +
            self.foundation_strength * 0.20 +
            self.signal_coherence    * 0.20 +
            self.momentum_arc        * 0.10
        )


@dataclass
class StackReport:
    stack_id: str
    token_address: str
    verdict: StackVerdict
    stack_score: float
    build_phase: str        # "peak"|"rising"|"falling"|"base"
    metrics: StackMetrics
    active_blocks: list     # active pattern names
    timestamp: float
