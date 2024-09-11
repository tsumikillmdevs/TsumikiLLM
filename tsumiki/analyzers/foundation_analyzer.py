from ..models import StackProfile


class FoundationAnalyzer:
    def score(self, t: StackProfile) -> float:
        s = 25.0

        # liquidity depth — the floor of the stack
        if t.liquidity_depth_score >= 80:
            s += 28
        elif t.liquidity_depth_score >= 60:
            s += 18
        elif t.liquidity_depth_score >= 40:
            s += 9
        elif t.liquidity_depth_score < 20:
            s -= 15

        # wallet concentration penalty
        if t.wallet_concentration <= 15:
            s += 22
        elif t.wallet_concentration <= 25:
            s += 14
        elif t.wallet_concentration <= 40:
            s += 6
        elif t.wallet_concentration > 60:
            s -= 20

        # chain age — more established = stronger base
        if t.chain_age_days >= 90:
            s += 15
        elif t.chain_age_days >= 30:
            s += 9
        elif t.chain_age_days >= 7:
            s += 4

        # dev commitment
        if t.dev_commitment_score >= 70:
            s += 10
        elif t.dev_commitment_score >= 50:
            s += 5

        return max(0.0, min(100.0, s))

    def foundation_flags(self, t: StackProfile) -> list[str]:
        flags = []
        if t.liquidity_depth_score < 20:
            flags.append("Liquidity critically low — foundation unstable")
        if t.wallet_concentration > 60:
            flags.append("Top wallets hold majority — concentration extreme")
        if t.chain_age_days < 3:
            flags.append("Token too young — foundation unproven")
        if t.dev_commitment_score < 30:
            flags.append("Dev commitment low — builder signal absent")
        return flags
