<template>
  <div class="stack-card" :class="`v-${report.verdict.toLowerCase()}`">
    <div class="card-top">
      <span class="stack-id">{{ report.stack_id }}</span>
      <span class="phase-pill" :class="`phase-${report.build_phase}`">{{ report.build_phase }}</span>
    </div>
    <div class="verdict-row">
      <span class="verdict">{{ report.verdict }}</span>
      <span class="score">{{ report.stack_score.toFixed(1) }}</span>
    </div>
    <div class="token">{{ report.token_address }}</div>
    <div class="blocks-visual">
      <div
        v-for="(val, key) in report.metrics"
        :key="key"
        class="block"
        :style="{ height: val * 0.6 + 'px' }"
        :title="`${fmtKey(key)}: ${val.toFixed(1)}`"
      />
    </div>
    <div class="metrics">
      <div v-for="(val, key) in report.metrics" :key="key" class="metric-row">
        <span class="m-label">{{ fmtKey(key) }}</span>
        <div class="m-track"><div class="m-fill" :style="{ width: val + '%' }" /></div>
        <span class="m-val">{{ val.toFixed(0) }}</span>
      </div>
    </div>
    <div v-if="report.active_blocks.length" class="active-blocks">
      <span v-for="b in report.active_blocks" :key="b" class="block-tag">{{ b }}</span>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { StackReport } from "./types";
defineProps<{ report: StackReport }>();
function fmtKey(k: string): string {
  return k.replace(/_/g, " ").replace(/\b\w/g, c => c.toUpperCase());
}
</script>

<style scoped>
.stack-card {
  background: #050a0f;
  border: 1px solid #0d1520;
  border-radius: 8px;
  padding: 16px;
  font-family: "Space Mono", monospace;
  color: #b0c4de;
  transition: border-color 0.2s;
}
.stack-card:hover { border-color: currentColor; }
.card-top { display: flex; justify-content: space-between; margin-bottom: 8px; }
.stack-id { font-size: 0.78rem; font-weight: 700; letter-spacing: 3px; opacity: 0.7; }
.phase-pill { font-size: 0.58rem; font-weight: 700; padding: 2px 8px; border-radius: 10px; }
.phase-peak    { background: #164e63; color: #22d3ee; }
.phase-rising  { background: #14532d; color: #4ade80; }
.phase-falling { background: #450a0a; color: #f87171; }
.phase-base    { background: #1c1917; color: #a8a29e; }
.verdict-row { display: flex; align-items: baseline; gap: 12px; margin-bottom: 2px; }
.verdict { font-size: 1.5rem; font-weight: 700; letter-spacing: 3px; }
.score { font-size: 1.5rem; font-weight: 700; opacity: 0.5; }
.token { font-size: 0.58rem; color: #2a3a4a; margin-bottom: 12px; word-break: break-all; }

.blocks-visual {
  display: flex; gap: 3px; align-items: flex-end;
  height: 62px; margin-bottom: 12px; padding: 0 2px;
}
.block {
  flex: 1; min-height: 4px; max-height: 60px;
  background: currentColor; opacity: 0.35; border-radius: 2px 2px 0 0;
  transition: opacity 0.2s;
}
.block:hover { opacity: 0.7; }

.metrics { display: flex; flex-direction: column; gap: 4px; margin-bottom: 10px; }
.metric-row { display: grid; grid-template-columns: 150px 1fr 30px; align-items: center; gap: 6px; }
.m-label { font-size: 0.58rem; color: #4a6080; }
.m-track { height: 2px; background: #0d1520; border-radius: 1px; overflow: hidden; }
.m-fill { height: 100%; background: currentColor; opacity: 0.6; }
.m-val { font-size: 0.62rem; text-align: right; opacity: 0.6; }

.active-blocks { display: flex; flex-wrap: wrap; gap: 4px; }
.block-tag { font-size: 0.55rem; padding: 2px 6px; border: 1px solid currentColor; border-radius: 2px; opacity: 0.55; }

/* verdicts */
.v-tower     { border-color: #22d3ee; color: #22d3ee; }
.v-fortress  { border-color: #60a5fa; color: #60a5fa; }
.v-structure { border-color: #4ade80; color: #4ade80; }
.v-scaffold  { border-color: #facc15; color: #facc15; }
.v-rubble    { border-color: #f97316; color: #f97316; }
.v-dust      { border-color: #1e2a35; color: #2a3a4a; }
</style>
