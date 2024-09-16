import hashlib
import time

from .models import StackProfile, StackMetrics, StackReport, StackVerdict
from .analyzers.stack_analyzer import StackAnalyzer
from .analyzers.velocity_analyzer import VelocityAnalyzer
from .analyzers.foundation_analyzer import FoundationAnalyzer
from .agents.coherence_agent import CoherenceAgent
from .agents.arc_agent import ArcAgent


class StackEngine:
    def __init__(self):
        self._stack     = StackAnalyzer()
        self._velocity  = VelocityAnalyzer()
        self._foundation = FoundationAnalyzer()
        self._coherence = CoherenceAgent()
        self._arc       = ArcAgent()

    def build(self, t: StackProfile) -> StackReport:
        metrics = StackMetrics(
            block_velocity      = self._velocity.score(t),
            stack_depth         = self._stack.score(t),
            foundation_strength = self._foundation.score(t),
            signal_coherence    = self._coherence.score(t),
            momentum_arc        = self._arc.score(t),
        )
        score   = metrics.weighted_score()
        return StackReport(
            stack_id      = self._stack_id(t.token_address),
            token_address = t.token_address,
            verdict       = self._verdict(score),
            stack_score   = round(score, 2),
            build_phase   = self._build_phase(score, t),
            metrics       = metrics,
            active_blocks = self._stack.active_blocks(t),
            timestamp     = time.time(),
        )

    def build_batch(self, profiles: list[StackProfile]) -> list[StackReport]:
        reports = [self.build(p) for p in profiles]
        return sorted(reports, key=lambda r: r.stack_score, reverse=True)

    @staticmethod
    def _stack_id(address: str) -> str:
        return hashlib.sha256(address.encode()).hexdigest()[:8].upper()

    @staticmethod
    def _build_phase(score: float, t: StackProfile) -> str:
        if t.momentum_24h < -5:
            return "falling"
        if score >= 80:
            return "peak"
        if score >= 55 and t.momentum_24h >= 0:
            return "rising"
        return "base"

    @staticmethod
    def _verdict(score: float) -> StackVerdict:
        if score >= 90: return StackVerdict.TOWER
        if score >= 75: return StackVerdict.FORTRESS
        if score >= 60: return StackVerdict.STRUCTURE
        if score >= 40: return StackVerdict.SCAFFOLD
        if score >= 20: return StackVerdict.RUBBLE
        return StackVerdict.DUST
