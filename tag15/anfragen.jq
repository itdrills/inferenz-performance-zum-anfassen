.benchmarks[0].requests.successful
| (map(.request_start_time) | min) as $los
| sort_by(.request_start_time)[]
| [
    (.request_start_time - $los | round),
    (.time_to_first_token_ms / 100 | round / 10),
    (.request_latency * 10 | round / 10)
  ]
