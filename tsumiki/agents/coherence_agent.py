import os
from ..models import StackProfile


class CoherenceAgent:
    """Scores signal_coherence — how aligned all signals are across windows."""

    def score(self, t: StackProfile) -> float:
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if api_key:
            try:
                return self._llm_score(t, api_key)
            except Exception:
                pass
        return self._heuristic_score(t)

    def _heuristic_score(self, t: StackProfile) -> float:
        s = 40.0

        # all three windows positive = strong coherence
        positive_windows = sum([
            t.momentum_1h > 0,
            t.momentum_4h > 0,
            t.momentum_24h > 0,
        ])
        s += positive_windows * 10

        # stack consistency is a direct coherence proxy
        s += t.stack_consistency * 25

        # social + dev both high = narrative coherence
        if t.social_stack_score >= 60 and t.dev_commitment_score >= 60:
            s += 12
        elif t.social_stack_score >= 40 or t.dev_commitment_score >= 40:
            s += 5

        # contradictory signals: 1h up but 24h heavily down
        if t.momentum_1h > 5 and t.momentum_24h < -15:
            s -= 18

        return max(0.0, min(100.0, s))

    def _llm_score(self, t: StackProfile, api_key: str) -> float:
        import anthropic
        client = anthropic.Anthropic(api_key=api_key)
        prompt = (
            f"Solana token signal coherence analysis:\n"
            f"- momentum_1h: {t.momentum_1h}\n"
            f"- momentum_4h: {t.momentum_4h}\n"
            f"- momentum_24h: {t.momentum_24h}\n"
            f"- stack_consistency: {t.stack_consistency}\n"
            f"- social_stack_score: {t.social_stack_score}\n"
            f"- dev_commitment_score: {t.dev_commitment_score}\n"
            f"Rate signal coherence 0-100. Reply with only the number."
        )
        msg = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=8,
            messages=[{"role": "user", "content": prompt}],
        )
        return max(0.0, min(100.0, float(msg.content[0].text.strip())))
