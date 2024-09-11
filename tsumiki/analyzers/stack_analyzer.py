from ..models import StackProfile

_STACK_PATTERNS: dict = {
    "velocity_positive":  lambda t: t.momentum_1h > 3 and t.momentum_4h > 0,
    "multi_window_align": lambda t: t.momentum_1h > 0 and t.momentum_4h > 0 and t.momentum_24h > 0,
    "volume_surge":       lambda t: t.volume_growth_ratio >= 2.5,
    "holder_stacking":    lambda t: t.holder_stack_rate >= 0.05,
    "low_concentration":  lambda t: t.wallet_concentration <= 25,
    "buy_dominant":       lambda t: t.buy_pressure_index >= 0.65,
    "deep_liquidity":     lambda t: t.liquidity_depth_score >= 60,
    "social_amplified":   lambda t: t.social_stack_score >= 70,
    "dev_engaged":        lambda t: t.dev_commitment_score >= 60,
    "consistent_stack":   lambda t: t.stack_consistency >= 0.70,
}


class StackAnalyzer:
    def score(self, t: StackProfile) -> float:
        matched = sum(1 for fn in _STACK_PATTERNS.values() if fn(t))
        return float(matched * 10)

    def active_blocks(self, t: StackProfile) -> list[str]:
        return [name for name, fn in _STACK_PATTERNS.items() if fn(t)]

    def stack_flags(self, t: StackProfile) -> list[str]:
        flags = []
        if t.momentum_1h <= 0 and t.momentum_4h <= 0:
            flags.append("All momentum windows negative — stack collapsing")
        if t.wallet_concentration > 50:
            flags.append("High wallet concentration — whale exit risk")
        if t.buy_pressure_index < 0.40:
            flags.append("Sell pressure dominant — buyers not stacking")
        if t.volume_growth_ratio < 0.5:
            flags.append("Volume declining — momentum draining from stack")
        if t.stack_consistency < 0.30:
            flags.append("Low cross-window consistency — incoherent signals")
        return flags
