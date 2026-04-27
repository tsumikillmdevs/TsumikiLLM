<div align="center">

<img src="https://capsule-render.vercel.app/api?type=wave&color=0e7490,164e63,0c4a6e&height=220&section=header&text=TsumikiLLM&fontSize=80&fontColor=e0f2fe&animation=twinkling&fontAlignY=45&desc=solana%20signal%20stacking%20engine&descSize=18&descAlignY=68&descColor=7dd3fc" />

<br/>

[![Tests](https://github.com/tsumikillm/TsumikiLLM/actions/workflows/test.yml/badge.svg)](https://github.com/tsumikillm/TsumikiLLM/actions)
&nbsp;
[![Python](https://img.shields.io/badge/python-3.10+-22d3ee?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![TypeScript](https://img.shields.io/badge/typescript-5.3-0ea5e9?style=for-the-badge&logo=typescript&logoColor=white)](https://typescriptlang.org)
[![Vue 3](https://img.shields.io/badge/vue-3.4-06b6d4?style=for-the-badge&logo=vue.js&logoColor=white)](https://vuejs.org)
[![License](https://img.shields.io/badge/license-MIT-38bdf8?style=for-the-badge)](LICENSE)

<br/>

**`CA: TSUMLM — 2dhk2ThMzjYFerUpc12KmWtVTUudJNos6sq3TAvXpump`**

<br/>

```
▓  ▓▓  ▓▓▓  ▓▓  ▓
```
*stack signals. build a picture. know what you're buying.*

</div>

---

## what is this

most token analysis gives you a snapshot. one price. one holder count. one number at one moment.

TsumikiLLM stacks signals across multiple time windows — 1h, 4h, 24h — and builds a layered momentum picture. not what the token looks like right now. what direction it's building in. whether the signals are aligned or contradicting each other. whether the foundation under the price action is real.

tsumiki (積み木) means building blocks in Japanese. that's exactly what this is — stack enough good blocks, you get a TOWER. stack nothing, you get DUST.

---

## stack tiers

<table>
<tr><td align="center"><b>▓▓▓▓▓</b></td><td><b>TOWER</b></td><td>90+</td><td>every signal aligned — structural excellence</td></tr>
<tr><td align="center"><b>▓▓▓▓</b></td><td><b>FORTRESS</b></td><td>75–89</td><td>strong multi-window stack — well-built</td></tr>
<tr><td align="center"><b>▓▓▓</b></td><td><b>STRUCTURE</b></td><td>60–74</td><td>solid foundation — room to keep building</td></tr>
<tr><td align="center"><b>▓▓</b></td><td><b>SCAFFOLD</b></td><td>40–59</td><td>framework exists — signals unstable</td></tr>
<tr><td align="center"><b>▓</b></td><td><b>RUBBLE</b></td><td>20–39</td><td>stack collapsing — weak blocks throughout</td></tr>
<tr><td align="center"><b>·</b></td><td><b>DUST</b></td><td>0–19</td><td>nothing worth building on</td></tr>
</table>

---

## build phases

```
peak    →  score ≥ 80, momentum building     (apex of the stack)
rising  →  score ≥ 55, 24h momentum positive (blocks still stacking)
falling →  24h momentum < -5                 (stack coming apart)
base    →  everything else                   (floor, undecided)
```

---

## five metrics

```
┌─────────────────────────────────────────────────────────┐
│  block_velocity      ████████░░  0.25   momentum stacking speed    │
│  stack_depth         ████████░░  0.25   how many layers are active  │
│  foundation_strength ██████░░░░  0.20   LP + concentration + age    │
│  signal_coherence    ██████░░░░  0.20   signals pointing same way   │
│  momentum_arc        ████░░░░░░  0.10   trajectory shape            │
└─────────────────────────────────────────────────────────┘
```

### block_velocity
Measures 1h and 4h momentum with volume amplification. A stack that's moving fast with volume behind it scores high here. Negative momentum across both windows kills this score.

### stack_depth
Ten binary pattern checks. Each active pattern adds one layer to the stack. All ten active = 100. Zero = flat ground.

| Pattern | Condition |
|---------|-----------|
| `velocity_positive` | 1h > 3% AND 4h > 0 |
| `multi_window_align` | 1h, 4h, 24h all positive |
| `volume_surge` | volume_growth_ratio ≥ 2.5× |
| `holder_stacking` | holder_stack_rate ≥ 5%/hr |
| `low_concentration` | top 10 wallets ≤ 25% |
| `buy_dominant` | buy pressure index ≥ 0.65 |
| `deep_liquidity` | liquidity depth score ≥ 60 |
| `social_amplified` | social stack score ≥ 70 |
| `dev_engaged` | dev commitment score ≥ 60 |
| `consistent_stack` | cross-window consistency ≥ 0.70 |

### foundation_strength
The base the price is sitting on. High LP depth, low wallet concentration, established age, active dev. Without this, even a good velocity score means the stack has no floor.

### signal_coherence
Are all the signals telling the same story? 1h up but 24h down by 20% is not a good stack — it's a confusing one. Coherence measures whether the narrative is internally consistent.

### momentum_arc
The shape of the trajectory. Accelerating (24h < 4h < 1h, all positive) scores highest. Decelerating (1h < 4h) scores poorly. An ascending arc is the geometry of a building stack.

---

## install

```bash
pip install tsumiki
```

## quick start

```python
from tsumiki import StackEngine, StackProfile

engine = StackEngine()

profile = StackProfile(
    token_address="7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU",
    momentum_1h=8.0,
    momentum_4h=5.0,
    momentum_24h=12.0,
    volume_growth_ratio=3.2,
    holder_stack_rate=0.07,
    wallet_concentration=18.0,
    buy_pressure_index=0.72,
    liquidity_depth_score=75.0,
    social_stack_score=80.0,
    dev_commitment_score=70.0,
    chain_age_days=45,
    stack_consistency=0.82,
)

report = engine.build(profile)
print(report.verdict)        # FORTRESS
print(report.stack_score)    # 77.4
print(report.build_phase)    # rising
print(report.active_blocks)  # ['multi_window_align', 'volume_surge', ...]
```

## batch

```python
reports = engine.build_batch([p1, p2, p3])
# sorted by stack_score descending
```

---

## REST API

```bash
uvicorn tsumiki.server:app --reload
```

```
POST /build          →  StackReport
POST /build/batch    →  list[StackReport]
GET  /health         →  { "status": "ok" }
```

---

## CLI

```bash
cd ts && npm install && npm run build
node dist/cli.js build <token_address>
node dist/cli.js batch <t1> <t2> <t3>
```

---

## dashboard

```bash
cd dashboard && npm install && npm run dev
# → http://localhost:3000
```

---

## docker

```bash
docker-compose up
```

---

## development

```bash
git clone https://github.com/tsumikillm/TsumikiLLM.git
cd TsumikiLLM
pip install -e ".[dev]"
pytest tests/ -v   # 98+ tests
```

---

## architecture

```
StackProfile (input)
    │
    ├─ VelocityAnalyzer    →  block_velocity      (1h/4h/volume/buy pressure)
    ├─ StackAnalyzer       →  stack_depth         (10-pattern block check)
    ├─ FoundationAnalyzer  →  foundation_strength (LP + concentration + age)
    ├─ CoherenceAgent      →  signal_coherence    (Claude Haiku)
    └─ ArcAgent            →  momentum_arc        (Claude Haiku)
              │
              ▼
         StackEngine
              │
              ▼
         StackReport
    verdict + stack_score + build_phase + active_blocks
```

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=wave&color=0c4a6e,164e63,0e7490&height=120&section=footer&reversal=true&animation=twinkling" />

</div>
