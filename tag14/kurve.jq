.benchmarks[] | [
  .config.strategy.rate,
  (.metrics.request_totals.successful * .metrics.slo_attainment | round),
  (.metrics.requests_per_second.successful.mean * 100 | round / 100)
]
