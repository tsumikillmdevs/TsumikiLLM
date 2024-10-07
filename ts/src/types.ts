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

export interface ProfileRequest {
  token_address: string;
  momentum_1h: number;
  momentum_4h: number;
  momentum_24h: number;
  volume_growth_ratio: number;
  holder_stack_rate: number;
  wallet_concentration: number;
  buy_pressure_index: number;
  liquidity_depth_score: number;
  social_stack_score: number;
  dev_commitment_score: number;
  chain_age_days: number;
  stack_consistency: number;
}
