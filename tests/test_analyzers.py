import pytest
from tsumiki.models import StackProfile
from tsumiki.analyzers.stack_analyzer import StackAnalyzer, _STACK_PATTERNS
from tsumiki.analyzers.velocity_analyzer import VelocityAnalyzer
from tsumiki.analyzers.foundation_analyzer import FoundationAnalyzer


def profile(**kw) -> StackProfile:
    d = dict(
        token_address="AnalyzerCA",
        momentum_1h=8.0, momentum_4h=5.0, momentum_24h=12.0,
        volume_growth_ratio=3.2, holder_stack_rate=0.07,
        wallet_concentration=18.0, buy_pressure_index=0.72,
        liquidity_depth_score=75.0, social_stack_score=80.0,
        dev_commitment_score=70.0, chain_age_days=45,
        stack_consistency=0.82,
    )
    d.update(kw)
    return StackProfile(**d)


class TestStackAnalyzer:
    def setup_method(self): self.a = StackAnalyzer()

    def test_returns_float(self):    assert isinstance(self.a.score(profile()), float)
    def test_range(self):            assert 0.0 <= self.a.score(profile()) <= 100.0
    def test_10_patterns(self):      assert len(_STACK_PATTERNS) == 10

    def test_all_match(self):
        s = self.a.score(profile())
        assert s == 100.0

    def test_none_match(self):
        s = self.a.score(profile(
            momentum_1h=-1.0, momentum_4h=-1.0, momentum_24h=-1.0,
            volume_growth_ratio=0.5, holder_stack_rate=0.01,
            wallet_concentration=80.0, buy_pressure_index=0.20,
            liquidity_depth_score=10.0, social_stack_score=20.0,
            dev_commitment_score=20.0, stack_consistency=0.10,
        ))
        assert s == 0.0

    def test_partial_three(self):
        # only: low_concentration(<=25), deep_liquidity(>=60), dev_engaged(>=60)
        s = self.a.score(profile(
            momentum_1h=1.0, momentum_4h=-1.0, momentum_24h=-1.0,
            volume_growth_ratio=1.0, holder_stack_rate=0.01,
            wallet_concentration=20.0, buy_pressure_index=0.30,
            liquidity_depth_score=65.0, social_stack_score=30.0,
            dev_commitment_score=65.0, stack_consistency=0.30,
        ))
        assert s == 30.0

    def test_active_blocks_list(self):   assert isinstance(self.a.active_blocks(profile()), list)
    def test_active_blocks_nonempty(self): assert len(self.a.active_blocks(profile())) > 0

    def test_multi_window_align_pattern(self):
        assert "multi_window_align" in self.a.active_blocks(profile(
            momentum_1h=2.0, momentum_4h=1.0, momentum_24h=0.5
        ))

    def test_no_multi_window_negative(self):
        assert "multi_window_align" not in self.a.active_blocks(profile(
            momentum_1h=-1.0, momentum_4h=-1.0, momentum_24h=-1.0
        ))

    def test_flags_bad_stack(self):
        flags = self.a.stack_flags(profile(
            momentum_1h=-2.0, momentum_4h=-3.0,
            wallet_concentration=70.0, buy_pressure_index=0.25,
            volume_growth_ratio=0.3, stack_consistency=0.15,
        ))
        assert len(flags) > 0

    def test_flags_clean_empty(self):
        flags = self.a.stack_flags(profile())
        assert len(flags) == 0


class TestVelocityAnalyzer:
    def setup_method(self): self.a = VelocityAnalyzer()

    def test_returns_float(self):    assert isinstance(self.a.score(profile()), float)
    def test_range(self):            assert 0.0 <= self.a.score(profile()) <= 100.0

    def test_high_momentum_boosts(self):
        low  = self.a.score(profile(momentum_1h=0.5, momentum_4h=0.5))
        high = self.a.score(profile(momentum_1h=12.0, momentum_4h=8.0))
        assert high > low

    def test_negative_momentum_penalized(self):
        pos = self.a.score(profile(momentum_1h=5.0, momentum_4h=3.0))
        neg = self.a.score(profile(momentum_1h=-5.0, momentum_4h=-5.0))
        assert pos > neg

    def test_volume_surge_boosts(self):
        low  = self.a.score(profile(volume_growth_ratio=0.4))
        high = self.a.score(profile(volume_growth_ratio=3.5))
        assert high > low

    def test_buy_pressure_boosts(self):
        low  = self.a.score(profile(buy_pressure_index=0.30))
        high = self.a.score(profile(buy_pressure_index=0.80))
        assert high > low

    def test_all_negative_low_score(self):
        v = self.a.score(profile(
            momentum_1h=-8.0, momentum_4h=-6.0,
            volume_growth_ratio=0.2, buy_pressure_index=0.20
        ))
        assert v < 20

    def test_flags_negative_momentum(self):
        flags = self.a.velocity_flags(profile(momentum_1h=-3.0, momentum_4h=-2.0))
        assert any("momentum" in f.lower() for f in flags)

    def test_flags_clean_empty(self):
        flags = self.a.velocity_flags(profile(
            momentum_1h=8.0, momentum_4h=5.0,
            volume_growth_ratio=3.0, buy_pressure_index=0.75
        ))
        assert len(flags) == 0


class TestFoundationAnalyzer:
    def setup_method(self): self.a = FoundationAnalyzer()

    def test_returns_float(self):    assert isinstance(self.a.score(profile()), float)
    def test_range(self):            assert 0.0 <= self.a.score(profile()) <= 100.0

    def test_deep_liquidity_boosts(self):
        low  = self.a.score(profile(liquidity_depth_score=10.0))
        high = self.a.score(profile(liquidity_depth_score=85.0))
        assert high > low

    def test_low_concentration_boosts(self):
        high_conc = self.a.score(profile(wallet_concentration=70.0))
        low_conc  = self.a.score(profile(wallet_concentration=12.0))
        assert low_conc > high_conc

    def test_older_token_boosts(self):
        young = self.a.score(profile(chain_age_days=1))
        old   = self.a.score(profile(chain_age_days=120))
        assert old > young

    def test_weak_foundation_score(self):
        v = self.a.score(profile(
            liquidity_depth_score=5.0, wallet_concentration=75.0,
            chain_age_days=1, dev_commitment_score=10.0
        ))
        assert v < 20

    def test_flags_low_liquidity(self):
        flags = self.a.foundation_flags(profile(liquidity_depth_score=10.0))
        assert any("liquidity" in f.lower() for f in flags)

    def test_flags_high_concentration(self):
        flags = self.a.foundation_flags(profile(wallet_concentration=70.0))
        assert any("concentration" in f.lower() or "wallet" in f.lower() for f in flags)

    def test_flags_clean_empty(self):
        flags = self.a.foundation_flags(profile(
            liquidity_depth_score=80.0, wallet_concentration=15.0,
            chain_age_days=90, dev_commitment_score=75.0
        ))
        assert len(flags) == 0
