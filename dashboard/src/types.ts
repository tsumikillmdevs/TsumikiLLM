export type StackVerdict =
  | "TOWER" | "FORTRESS" | "STRUCTURE"
  | "SCAFFOLD" | "RUBBLE" | "DUST";

export type BuildPhase = "peak" | "rising" | "falling" | "base";

export interface StackMetrics {
  block_velocity: number;
  stack_depth: number;
  foundation_strength: number;
  signal_coherence: number;
  momentum_arc: number;
}

export interface StackReport {
  stack_id: string;
  token_address: string;
  verdict: StackVerdict;
  stack_score: number;
  build_phase: BuildPhase;
  metrics: StackMetrics;
  active_blocks: string[];
  timestamp: number;
}
