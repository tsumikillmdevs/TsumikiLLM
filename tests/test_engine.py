import pytest
from tsumiki.models import StackProfile, StackVerdict, StackReport
from tsumiki.engine import StackEngine


def profile(**kw) -> StackProfile:
    d = dict(
        token_address="EngineCA",
        momentum_1h=8.0, momentum_4h=5.0, momentum_24h=12.0,
        volume_growth_ratio=3.2, holder_stack_rate=0.07,
        wallet_concentration=18.0, buy_pressure_index=0.72,
        liquidity_depth_score=75.0, social_stack_score=80.0,
        dev_commitment_score=70.0, chain_age_days=45,
        stack_consistency=0.82,
    )
    d.update(kw)
    return StackProfile(**d)


class TestStackEngine:
    def setup_method(self): self.e = StackEngine()

    def test_returns_report(self):       assert isinstance(self.e.build(profile()), StackReport)
    def test_score_float(self):          assert isinstance(self.e.build(profile()).stack_score, float)
    def test_score_range(self):
        s = self.e.build(profile()).stack_score
        assert 0.0 <= s <= 100.0

    def test_stack_id_length(self):      assert len(self.e.build(profile()).stack_id) == 8
    def test_address_passthrough(self):
        r = self.e.build(profile(token_address="XYZCA"))
        assert r.token_address == "XYZCA"

    def test_verdict_is_enum(self):      assert isinstance(self.e.build(profile()).verdict, StackVerdict)
    def test_phase_valid(self):
        assert self.e.build(profile()).build_phase in ("peak", "rising", "falling", "base")

    def test_active_blocks_list(self):   assert isinstance(self.e.build(profile()).active_blocks, list)
    def test_timestamp_positive(self):   assert self.e.build(profile()).timestamp > 0

    def test_high_score_tower(self):
        r = self.e.build(profile(
            momentum_1h=15.0, momentum_4h=10.0, momentum_24h=20.0,
            volume_growth_ratio=4.0, holder_stack_rate=0.10,
            wallet_concentration=12.0, buy_pressure_index=0.85,
            liquidity_depth_score=90.0, social_stack_score=90.0,
            dev_commitment_score=85.0, chain_age_days=120,
            stack_consistency=0.95,
        ))
        assert r.verdict in (StackVerdict.TOWER, StackVerdict.FORTRESS)

    def test_low_score_dust(self):
        r = self.e.build(profile(
            momentum_1h=-5.0, momentum_4h=-8.0, momentum_24h=-15.0,
            volume_growth_ratio=0.2, holder_stack_rate=0.01,
            wallet_concentration=75.0, buy_pressure_index=0.20,
            liquidity_depth_score=5.0, social_stack_score=10.0,
            dev_commitment_score=10.0, chain_age_days=1,
            stack_consistency=0.10,
        ))
        assert r.verdict in (StackVerdict.DUST, StackVerdict.RUBBLE)

    def test_high_score_peak_phase(self):
        r = self.e.build(profile(
            momentum_1h=15.0, momentum_4h=10.0, momentum_24h=20.0,
            volume_growth_ratio=4.0, holder_stack_rate=0.10,
            wallet_concentration=12.0, buy_pressure_index=0.85,
            liquidity_depth_score=90.0, social_stack_score=90.0,
            dev_commitment_score=85.0, chain_age_days=120,
            stack_consistency=0.95,
        ))
        assert r.build_phase in ("peak", "rising")

    def test_negative_24h_falling(self):
        r = self.e.build(profile(momentum_24h=-10.0))
        assert r.build_phase == "falling"

    def test_blocks_not_empty_on_good(self):
        assert len(self.e.build(profile()).active_blocks) > 0

    def test_metrics_all_in_range(self):
        m = self.e.build(profile()).metrics
        for attr in ("block_velocity", "stack_depth", "foundation_strength",
                     "signal_coherence", "momentum_arc"):
            assert 0.0 <= getattr(m, attr) <= 100.0


class TestBuildBatch:
    def setup_method(self): self.e = StackEngine()

    def test_returns_list(self):
        r = self.e.build_batch([profile(), profile(token_address="T2")])
        assert isinstance(r, list)

    def test_sorted_desc(self):
        high = profile(
            momentum_1h=15.0, momentum_4h=10.0, momentum_24h=20.0,
            volume_growth_ratio=4.0, holder_stack_rate=0.10,
            wallet_concentration=12.0, buy_pressure_index=0.85,
            liquidity_depth_score=90.0, social_stack_score=90.0,
            dev_commitment_score=85.0, chain_age_days=120, stack_consistency=0.95,
        )
        low = profile(
            token_address="LowCA",
            momentum_1h=-5.0, momentum_4h=-8.0, momentum_24h=-15.0,
            volume_growth_ratio=0.2, holder_stack_rate=0.01,
            wallet_concentration=75.0, buy_pressure_index=0.20,
            liquidity_depth_score=5.0, social_stack_score=10.0,
            dev_commitment_score=10.0, chain_age_days=1, stack_consistency=0.10,
        )
        reports = self.e.build_batch([low, high])
        assert reports[0].stack_score >= reports[1].stack_score

    def test_empty_batch(self):         assert self.e.build_batch([]) == []
    def test_batch_count(self):
        t = [profile(token_address=f"T{i}") for i in range(5)]
        assert len(self.e.build_batch(t)) == 5

    def test_unique_stack_ids(self):
        t = [profile(token_address=f"Token{i}") for i in range(4)]
        ids = {r.stack_id for r in self.e.build_batch(t)}
        assert len(ids) == 4
