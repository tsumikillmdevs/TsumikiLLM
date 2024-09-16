import os
from ..models import StackProfile


class ArcAgent:
    """Scores momentum_arc — the shape and direction of the trajectory curve."""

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

        # ascending arc: 24h < 4h < 1h (accelerating)
        if t.momentum_1h > t.momentum_4h > t.momentum_24h > 0:
            s += 35

        # flat arc with 24h positive: stable build
        elif t.momentum_24h > 0 and abs(t.momentum_1h - t.momentum_4h) < 3:
            s += 20

        # descending arc: 1h < 4h (decelerating)
        elif t.momentum_1h < t.momentum_4h:
            s -= 15

        # holder accumulation rate shapes the arc
        if t.holder_stack_rate >= 0.08:
            s += 15
        elif t.holder_stack_rate >= 0.04:
            s += 7

        # deeply negative 24h kills any arc narrative
        if t.momentum_24h < -20:
            s -= 20

        return max(0.0, min(100.0, s))

    def _llm_score(self, t: StackProfile, api_key: str) -> float:
        import anthropic
        client = anthropic.Anthropic(api_key=api_key)
        prompt = (
            f"Solana token momentum arc analysis:\n"
            f"- momentum_1h: {t.momentum_1h}\n"
            f"- momentum_4h: {t.momentum_4h}\n"
            f"- momentum_24h: {t.momentum_24h}\n"
            f"- holder_stack_rate: {t.holder_stack_rate}\n"
            f"Rate momentum arc quality 0-100. Reply with only the number."
        )
        msg = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=8,
            messages=[{"role": "user", "content": prompt}],
        )
        return max(0.0, min(100.0, float(msg.content[0].text.strip())))
