# LLM Inference Performance Engineering – companion repository

Files for the course **LLM Inference Performance Engineering** (German: *LLM-Inferenz: Performance messen und optimieren*) by ITDrills.
It will be free to read on itdrills.com (English) and itdrills.de (German).

You measure a real model server, find out how many requests it handles on time and test every lever on its own:
threads, batching, KV cache, prefix cache, quantization, speculative decoding. Then you work out cost per token and a
capacity plan. No GPU, no cloud account.

## The lab

| VM | Role | Runs |
|---|---|---|
| `inf1` (4 vCPU, 16 GB, 172.16.0.233) | the cable car | model server (llama.cpp, one day vLLM) in Docker |
| `last1` (4 vCPU, 12 GB, 172.16.0.51) | the stopwatch | GuideLLM, `curl`, `jq` |

Replace `172.16.0.233` with the address of your own model server.

## Files

| Folder | Topic | Files |
|---|---|---|
| `modelle` | Checksums | `SHA256SUMS` for the model files; the models themselves are not included |
| `tag00` | Preparation | first request, first small run |
| `tag01` | One request in pieces | prompts for timing, streaming and token counting |
| `tag02` | Measuring honestly | a run with a fixed number of requests and one with a fixed time |
| `tag04` | Load profiles | chat, documents, summaries; fixed users, fixed rate, random arrivals |
| `tag05` | Capacity curve | six rates in three orders, with targets (SLOs) |
| `tag06` | Batching | short, long and mixed load |
| `tag07` | KV cache | `jq` filters that build long prompts |
| `tag08` | Prefix cache | prompt templates that keep or destroy the cache hit, load with shared documents |
| `tag09` | Quantization: speed | load files and a `jq` filter for the results |
| `tag10` | Quantization: quality | 24 fixed tasks and `pruefen.py`, which scores them |
| `tag11` | Speculative decoding | load file and `jq` filters for speed |
| `tag12` | vLLM | requests and load for the second server |
| `tag13` | Cost per token | `kosten.py` and its assumptions in `annahmen.json` |
| `tag14` | Capacity planning | files to calibrate a simulator, a new load profile, nginx in front of two servers |
| `tag15` | Competition | target and warm-up load, `jq` filters for the analysis |

Files keep the last state of each day. The course shows every step in between. Names and comments are in German, as in the course.

**The numbers are yours to measure.** Results depend on CPU, memory and neighbors on the host. The prices in
`annahmen.json` are examples, not offers.

**For the lab only.** The model server has no TLS and no login. Do not expose it to the internet.

## Versions (checked 2026-12-29)

Ubuntu 24.04 · Docker 29.10.2 · llama.cpp v1.2.0 · vLLM 0.36.0 (CPU image) · GuideLLM 0.9.0 · llm-d-inference-sim 1.1.0 ·
Qwen3-0.6B and Qwen3-1.7B (Apache 2.0)

Tested on x86-64 VMs with AVX2.

## License

MIT
