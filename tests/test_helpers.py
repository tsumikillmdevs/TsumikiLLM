import hashlib
import pytest
from tsumiki.engine import StackEngine
from tsumiki.models import StackVerdict, StackProfile


def profile(**kw) -> StackProfile:
    d = dict(
        token_address="HelpersCA",
        momentum_1h=8.0, momentum_4h=5.0, momentum_24h=12.0,
        volume_growth_ratio=3.2, holder_stack_rate=0.07,
        wallet_concentration=18.0, buy_pressure_index=0.72,
        liquidity_depth_score=75.0, social_stack_score=80.0,
        dev_commitment_score=70.0, chain_age_days=45,
        stack_consistency=0.82,
    )
    d.update(kw)
    return StackProfile(**d)


class TestStackId:
    def test_length(self):       assert len(StackEngine._stack_id("x")) == 8
    def test_uppercase(self):    s = StackEngine._stack_id("x"); assert s == s.upper()
    def test_deterministic(self): assert StackEngine._stack_id("abc") == StackEngine._stack_id("abc")
    def test_different(self):    assert StackEngine._stack_id("a") != StackEngine._stack_id("b")
    def test_sha256(self):
        addr = "TestToken"
        assert StackEngine._stack_id(addr) == hashlib.sha256(addr.encode()).hexdigest()[:8].upper()


class TestBuildPhase:
    def test_peak_at_80(self):
        p = profile()
        assert StackEngine._build_phase(80.0, p) == "peak"

    def test_peak_at_100(self):
        p = profile()
        assert StackEngine._build_phase(100.0, p) == "peak"

    def test_rising_mid_positive(self):
        p = profile(momentum_24h=5.0)
        assert StackEngine._build_phase(60.0, p) == "rising"

    def test_falling_negative_24h(self):
        p = profile(momentum_24h=-10.0)
        assert StackEngine._build_phase(45.0, p) == "falling"

    def test_base_default(self):
        p = profile(momentum_24h=0.0)
        assert StackEngine._build_phase(45.0, p) == "base"


class TestVerdictThresholds:
    def test_tower_90(self):        assert StackEngine._verdict(90.0) == StackVerdict.TOWER
    def test_tower_100(self):       assert StackEngine._verdict(100.0) == StackVerdict.TOWER
    def test_fortress_75(self):     assert StackEngine._verdict(75.0) == StackVerdict.FORTRESS
    def test_fortress_89(self):     assert StackEngine._verdict(89.9) == StackVerdict.FORTRESS
    def test_structure_60(self):    assert StackEngine._verdict(60.0) == StackVerdict.STRUCTURE
    def test_structure_74(self):    assert StackEngine._verdict(74.9) == StackVerdict.STRUCTURE
    def test_scaffold_40(self):     assert StackEngine._verdict(40.0) == StackVerdict.SCAFFOLD
    def test_scaffold_59(self):     assert StackEngine._verdict(59.9) == StackVerdict.SCAFFOLD
    def test_rubble_20(self):       assert StackEngine._verdict(20.0) == StackVerdict.RUBBLE
    def test_rubble_39(self):       assert StackEngine._verdict(39.9) == StackVerdict.RUBBLE
    def test_dust_0(self):          assert StackEngine._verdict(0.0) == StackVerdict.DUST
    def test_dust_19(self):         assert StackEngine._verdict(19.9) == StackVerdict.DUST
