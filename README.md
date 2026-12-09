# llm-inference-bench

Benchmarking and optimising LLM inference serving on GPU: latency percentiles
(p50/p99/p99.9), throughput, time-to-first-token, and the measured effect of
batching strategy, quantisation and speculative decoding.

Work in progress.

## Layout
- `src/bench/` — library code
- `scripts/` — manual runs
- `tests/` — pytest
- `results/` — raw benchmark data