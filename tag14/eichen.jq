.benchmarks[0] | [
  .requests.successful[0].prompt_tokens,
  (.metrics.time_to_first_token_ms.successful.percentiles.p50 | round),
  (.metrics.inter_token_latency_ms.successful.percentiles.p50 | round),
  (.metrics.request_latency.successful.percentiles.p50 * 10 | round / 10),
  (.metrics.output_tokens_per_second.successful.mean * 10 | round / 10)
]
