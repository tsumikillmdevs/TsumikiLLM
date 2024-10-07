#!/usr/bin/env node
import axios from "axios";
import type { StackReport, ProfileRequest } from "./types";

const BASE = process.env.TSUMIKI_API ?? "http://localhost:8000";

const V: Record<string, string> = {
  TOWER:     "\x1b[96m", FORTRESS: "\x1b[34m",
  STRUCTURE: "\x1b[32m", SCAFFOLD: "\x1b[33m",
  RUBBLE:    "\x1b[31m", DUST:     "\x1b[90m",
};
const P: Record<string, string> = {
  peak:    "\x1b[96m", rising: "\x1b[32m",
  falling: "\x1b[31m", base:   "\x1b[33m",
};

const R = "\x1b[0m";
const c = (col: string, s: string) => col + s + R;
const bar = (v: number) => "█".repeat(Math.round(v / 10)).padEnd(10, "░");
const fmt = (n: number) => n.toFixed(1).padStart(5);

function print(r: StackReport): void {
  console.log("\n┌" + "─".repeat(56) + "┐");
  console.log(`│  ${c(V[r.verdict] ?? "", r.verdict.padEnd(9))}  ${r.stack_id}  PHASE ${c(P[r.build_phase] ?? "", r.build_phase.toUpperCase())}`);
  console.log(`│  ${r.token_address}`);
  console.log(`│  STACK SCORE  ${c(V[r.verdict] ?? "", fmt(r.stack_score))}`);
  console.log("├" + "─".repeat(56) + "┤");
  const m = r.metrics;
  for (const [k, v] of Object.entries(m) as [string, number][]) {
    console.log(`│  ${k.padEnd(20)} ${bar(v)}  ${fmt(v)}`);
  }
  if (r.active_blocks.length) {
    console.log("├" + "─".repeat(56) + "┤");
    const blocks = r.active_blocks.join("  •  ");
    console.log(`│  ${c("\x1b[96m", "▣")} ${blocks}`);
  }
  console.log("└" + "─".repeat(56) + "┘");
}

function demo(addr: string): ProfileRequest {
  return {
    token_address: addr,
    momentum_1h: 8.0, momentum_4h: 5.0, momentum_24h: 12.0,
    volume_growth_ratio: 3.2, holder_stack_rate: 0.07,
    wallet_concentration: 18.0, buy_pressure_index: 0.72,
    liquidity_depth_score: 75.0, social_stack_score: 80.0,
    dev_commitment_score: 70.0, chain_age_days: 45,
    stack_consistency: 0.82,
  };
}

async function build(addr: string): Promise<void> {
  try {
    const { data } = await axios.post<StackReport>(`${BASE}/build`, demo(addr));
    print(data);
  } catch (e: unknown) {
    if (axios.isAxiosError(e)) console.error(`API error: ${e.message}`);
    else throw e;
    process.exit(1);
  }
}

async function batch(addrs: string[]): Promise<void> {
  try {
    const profiles = addrs.map(demo);
    const { data } = await axios.post<StackReport[]>(`${BASE}/build/batch`, { profiles });
    console.log(`\nBatch: ${data.length} stacks sorted by score\n`);
    for (const r of data) print(r);
  } catch (e: unknown) {
    if (axios.isAxiosError(e)) console.error(`API error: ${e.message}`);
    else throw e;
    process.exit(1);
  }
}

async function main(): Promise<void> {
  const [cmd, ...rest] = process.argv.slice(2);
  if (!cmd || cmd === "help") {
    console.log("\nTsumikiLLM CLI — Solana Signal Stack Engine\n");
    console.log("  tsumiki build <token>         build stack for single token");
    console.log("  tsumiki batch <t1> <t2> ...   batch build + sort by score\n");
    return;
  }
  if (cmd === "build") {
    if (!rest[0]) { console.error("Usage: tsumiki build <token>"); process.exit(1); }
    await build(rest[0]);
  } else if (cmd === "batch") {
    if (!rest.length) { console.error("Usage: tsumiki batch <t1> <t2>..."); process.exit(1); }
    await batch(rest);
  } else {
    console.error(`Unknown: ${cmd}`); process.exit(1);
  }
}

main();
