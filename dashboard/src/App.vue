<template>
  <div class="app">
    <header class="header">
      <div class="logo-wrap">
        <span class="logo-blocks">
          <span class="b b1">▓</span><span class="b b2">▓</span><span class="b b3">▓</span><span class="b b4">▓</span><span class="b b5">▓</span>
        </span>
        <span class="logo-text">TSUMIKI<span class="logo-llm">LLM</span></span>
      </div>
      <p class="tagline">solana signal stacking engine — build a complete momentum picture</p>
      <div class="stat-bar" v-if="results.length">
        <span>stacks analyzed: <b>{{ results.length }}</b></span>
        <span>top score: <b>{{ topScore }}</b></span>
        <span>avg: <b>{{ avgScore }}</b></span>
      </div>
    </header>

    <div class="input-row">
      <input v-model="addr" class="addr-input" placeholder="token address..." @keyup.enter="run" />
      <button class="build-btn" :disabled="!addr || loading" @click="run">
        {{ loading ? "STACKING..." : "BUILD STACK" }}
      </button>
    </div>

    <div v-if="err" class="err">{{ err }}</div>

    <transition-group name="card" tag="div" class="grid">
      <StackCard v-for="r in results" :key="r.stack_id" :report="r" />
    </transition-group>

    <div v-if="!results.length && !loading" class="empty">
      <div class="empty-blocks">
        <span v-for="i in 5" :key="i" class="eb" :style="{ height: (i * 10) + 'px' }">▓</span>
      </div>
      <p>enter a token address to start stacking signals</p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from "vue";
import StackCard from "./StackCard.vue";
import type { StackReport } from "./types";

const addr = ref("");
const loading = ref(false);
const err = ref("");
const results = ref<StackReport[]>([]);

const topScore = computed(() =>
  results.value.length ? Math.max(...results.value.map(r => r.stack_score)).toFixed(1) : "—"
);
const avgScore = computed(() =>
  results.value.length
    ? (results.value.reduce((s, r) => s + r.stack_score, 0) / results.value.length).toFixed(1)
    : "—"
);

async function run() {
  if (!addr.value) return;
  loading.value = true; err.value = "";
  try {
    const res = await fetch("/build", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        token_address: addr.value,
        momentum_1h: 8.0, momentum_4h: 5.0, momentum_24h: 12.0,
        volume_growth_ratio: 3.2, holder_stack_rate: 0.07,
        wallet_concentration: 18.0, buy_pressure_index: 0.72,
        liquidity_depth_score: 75.0, social_stack_score: 80.0,
        dev_commitment_score: 70.0, chain_age_days: 45,
        stack_consistency: 0.82,
      }),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const r: StackReport = await res.json();
    results.value = [r, ...results.value].slice(0, 24);
    addr.value = "";
  } catch (e: unknown) {
    err.value = e instanceof Error ? e.message : "Failed";
  } finally {
    loading.value = false;
  }
}
</script>

<style>
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #020609; color: #b0c4de; font-family: "Space Mono", monospace; min-height: 100vh; }
.app { max-width: 1200px; margin: 0 auto; padding: 28px 16px; }

.header { margin-bottom: 28px; }
.logo-wrap { display: flex; align-items: flex-end; gap: 10px; margin-bottom: 6px; }
.logo-blocks { display: flex; gap: 2px; align-items: flex-end; }
.b { font-size: 1rem; opacity: 0.7; }
.b1 { color: #22d3ee; font-size: 0.6rem; }
.b2 { color: #22d3ee; font-size: 0.8rem; }
.b3 { color: #22d3ee; font-size: 1.1rem; }
.b4 { color: #22d3ee; font-size: 0.9rem; }
.b5 { color: #22d3ee; font-size: 0.7rem; }
.logo-text { font-size: 2rem; font-weight: 700; letter-spacing: 4px; color: #e0f2fe; }
.logo-llm { color: #22d3ee; }
.tagline { font-size: 0.65rem; color: #2a3a4a; letter-spacing: 1px; }
.stat-bar { display: flex; gap: 20px; margin-top: 10px; font-size: 0.65rem; color: #4a6a8a; }
.stat-bar b { color: #22d3ee; }

.input-row { display: flex; gap: 10px; margin-bottom: 20px; }
.addr-input {
  flex: 1; background: #050a0f; border: 1px solid #0d1520;
  border-radius: 4px; padding: 10px 14px; color: #b0c4de;
  font-family: inherit; font-size: 0.82rem; outline: none;
}
.addr-input:focus { border-color: #22d3ee; }
.build-btn {
  background: #164e63; color: #22d3ee; border: 1px solid #22d3ee;
  border-radius: 4px; padding: 10px 22px;
  font-family: inherit; font-size: 0.75rem; font-weight: 700;
  letter-spacing: 1px; cursor: pointer; transition: background 0.2s;
}
.build-btn:disabled { opacity: 0.3; cursor: default; }
.build-btn:not(:disabled):hover { background: #0e7490; }

.err { color: #f87171; font-size: 0.7rem; margin-bottom: 14px; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 14px; }
.empty { text-align: center; padding: 80px 0; color: #1e2a35; }
.empty-blocks { display: flex; gap: 4px; align-items: flex-end; justify-content: center; margin-bottom: 14px; }
.eb { color: #0d1520; font-size: 1.2rem; display: flex; align-items: flex-end; }
.empty p { font-size: 0.65rem; letter-spacing: 1px; }

.card-enter-active { transition: all 0.3s ease; }
.card-enter-from { opacity: 0; transform: translateY(-10px); }
</style>
