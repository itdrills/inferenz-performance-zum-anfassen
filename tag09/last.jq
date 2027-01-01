.benchmarks[0].metrics | {
  tokens_s: (.output_tokens_per_second.successful.mean * 10 | round / 10),
  ttft_ms: (.time_to_first_token_ms.successful.percentiles.p50 | round),
  itl_ms: (.inter_token_latency_ms.successful.percentiles.p50 | round),
  dauer_s: (.request_latency.successful.percentiles.p50 * 10 | round / 10)
}
