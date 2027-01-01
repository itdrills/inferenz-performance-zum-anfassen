.benchmarks[0].metrics | [
  .request_totals.successful,
  (.time_to_first_token_ms.successful.percentiles | .p50, .p90 | round),
  (.request_latency.successful.percentiles.p50 * 10 | round / 10),
  (.requests_per_second.successful.mean * 1000 | round / 1000)
]
