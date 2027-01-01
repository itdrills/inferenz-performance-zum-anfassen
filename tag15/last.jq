.benchmarks[0].metrics | [
  .request_totals.successful,
  (.time_to_first_token_ms.successful.percentiles | .p50, .p90 | . / 100 | round / 10),
  (.request_latency.successful.percentiles | .p50, .p90 | . * 10 | round / 10)
]
