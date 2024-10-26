# TsumikiLLM — Project Context

## What is this

Solana LLM signal stacking engine. Stacks multi-window momentum signals layer by layer — like building blocks — to construct a complete picture of token trajectory.

## Stack

Python 3.10+ — Core engine, 98+ tests  
FastAPI — REST oracle `/build` + `/build/batch`  
TypeScript — CLI  
Vue 3 + Vite — Dashboard  

## Verdict Tiers

| Tier | Score | Meaning |
|------|-------|---------|
| TOWER | 90+ | All blocks aligned — structural excellence |
| FORTRESS | 75-89 | Strong stack — solid across all windows |
| STRUCTURE | 60-74 | Foundation present — room to grow |
| SCAFFOLD | 40-59 | Framework exists — unstable signals |
| RUBBLE | 20-39 | Stack collapsing — weak fundamentals |
| DUST | 0-19 | Nothing worth building on |

## Build Phase

- `peak` — score ≥ 80 (unless falling)
- `rising` — score ≥ 55 and momentum_24h ≥ 0
- `falling` — momentum_24h < -5 (overrides peak)
- `base` — default

## Key Files

| Path | Role |
|------|------|
| tsumiki/models.py | StackProfile, StackMetrics, StackReport |
| tsumiki/engine.py | StackEngine — build() + build_batch() |
| tsumiki/analyzers/stack_analyzer.py | 10-pattern block check |
| tsumiki/analyzers/velocity_analyzer.py | 1h/4h momentum scoring |
| tsumiki/analyzers/foundation_analyzer.py | LP + concentration + age |
| tsumiki/agents/coherence_agent.py | signal_coherence (Claude Haiku) |
| tsumiki/agents/arc_agent.py | momentum_arc (Claude Haiku) |
