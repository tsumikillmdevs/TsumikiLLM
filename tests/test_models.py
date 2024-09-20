import pytest
from tsumiki.models import StackProfile, StackMetrics, StackReport, StackVerdict


def profile(**kw) -> StackProfile:
    d = dict(
        token_address="TsumikiCA",
        momentum_1h=8.0, momentum_4h=5.0, momentum_24h=12.0,
        volume_growth_ratio=3.2, holder_stack_rate=0.07,
        wallet_concentration=18.0, buy_pressure_index=0.72,
        liquidity_depth_score=75.0, social_stack_score=80.0,
        dev_commitment_score=70.0, chain_age_days=45,
        stack_consistency=0.82,
    )
    d.update(kw)
    return StackProfile(**d)


def metrics(**kw) -> StackMetrics:
    d = dict(
        block_velocity=72.0, stack_depth=80.0,
        foundation_strength=68.0, signal_coherence=74.0, momentum_arc=65.0,
    )
    d.update(kw)
    return StackMetrics(**d)


class TestStackProfile:
    def test_creates(self):              assert profile() is not None
    def test_address_field(self):        assert profile().token_address == "TsumikiCA"
    def test_momentum_1h_float(self):    assert isinstance(profile().momentum_1h, float)
    def test_momentum_4h_float(self):    assert isinstance(profile().momentum_4h, float)
    def test_chain_age_int(self):        assert isinstance(profile().chain_age_days, int)
    def test_buy_pressure_range(self):   assert 0.0 <= profile().buy_pressure_index <= 1.0
    def test_consistency_range(self):    assert 0.0 <= profile().stack_consistency <= 1.0
    def test_concentration_positive(self): assert profile().wallet_concentration >= 0


class TestStackMetrics:
    def test_weighted_float(self):
        assert isinstance(metrics().weighted_score(), float)

    def test_range(self):
        s = metrics().weighted_score()
        assert 0.0 <= s <= 100.0

    def test_all_zero(self):
        m = metrics(block_velocity=0, stack_depth=0,
                    foundation_strength=0, signal_coherence=0, momentum_arc=0)
        assert m.weighted_score() == 0.0

    def test_all_hundred(self):
        m = metrics(block_velocity=100, stack_depth=100,
                    foundation_strength=100, signal_coherence=100, momentum_arc=100)
        assert m.weighted_score() == 100.0

    def test_weights_sum(self):
        assert abs(sum(metrics().WEIGHTS.values()) - 1.0) < 1e-9

    def test_velocity_weight(self):     assert metrics().WEIGHTS["block_velocity"] == 0.25
    def test_depth_weight(self):        assert metrics().WEIGHTS["stack_depth"] == 0.25
    def test_foundation_weight(self):   assert metrics().WEIGHTS["foundation_strength"] == 0.20
    def test_coherence_weight(self):    assert metrics().WEIGHTS["signal_coherence"] == 0.20
    def test_arc_weight(self):          assert metrics().WEIGHTS["momentum_arc"] == 0.10


class TestStackVerdict:
    def test_six_tiers(self):           assert len(StackVerdict) == 6
    def test_tower(self):               assert StackVerdict.TOWER == "TOWER"
    def test_fortress(self):            assert StackVerdict.FORTRESS == "FORTRESS"
    def test_structure(self):           assert StackVerdict.STRUCTURE == "STRUCTURE"
    def test_scaffold(self):            assert StackVerdict.SCAFFOLD == "SCAFFOLD"
    def test_rubble(self):              assert StackVerdict.RUBBLE == "RUBBLE"
    def test_dust(self):                assert StackVerdict.DUST == "DUST"
    def test_is_str(self):              assert isinstance(StackVerdict.TOWER, str)
