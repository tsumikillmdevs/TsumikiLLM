from ..models import StackProfile


class VelocityAnalyzer:
    def score(self, t: StackProfile) -> float:
        s = 35.0

        # 1h momentum — the sharpest signal
        if t.momentum_1h >= 10:
            s += 20
        elif t.momentum_1h >= 5:
            s += 12
        elif t.momentum_1h >= 2:
            s += 6
        elif t.momentum_1h < 0:
            s -= 15

        # 4h alignment confirms the 1h isn't a spike
        if t.momentum_4h >= 5:
            s += 15
        elif t.momentum_4h >= 2:
            s += 8
        elif t.momentum_4h < 0:
            s -= 10

        # volume amplification
        if t.volume_growth_ratio >= 3.0:
            s += 15
        elif t.volume_growth_ratio >= 2.0:
            s += 8
        elif t.volume_growth_ratio >= 1.0:
            s += 3
        elif t.volume_growth_ratio < 0.5:
            s -= 10

        # buy pressure feeds velocity
        if t.buy_pressure_index >= 0.70:
            s += 10
        elif t.buy_pressure_index >= 0.55:
            s += 5
        elif t.buy_pressure_index < 0.40:
            s -= 8

        return max(0.0, min(100.0, s))

    def velocity_flags(self, t: StackProfile) -> list[str]:
        flags = []
        if t.momentum_1h < 0 and t.momentum_4h < 0:
            flags.append("Momentum negative across 1h and 4h — velocity stalled")
        if t.volume_growth_ratio < 0.5:
            flags.append("Volume below baseline — no fuel for momentum")
        if t.buy_pressure_index < 0.40:
            flags.append("Buy pressure low — sellers controlling the stack")
        return flags
