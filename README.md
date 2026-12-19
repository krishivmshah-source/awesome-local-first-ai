# awesome-local-first-ai

A curated directory of local inference engines, embedded vector/hybrid indexes, WebGPU runtimes, CRDT sync stores, and local developer tools.

Entries live in [`registry/projects.toml`](registry/projects.toml) and are checked in CI by [`tools/build_directory.py`](tools/build_directory.py) so license tags, memory floors, and active vs. archived status stay accurate.

![Category breakdown](assets/ecosystem-breakdown.svg)

## Contents

- [Quantized Inference Kernels](#quantized-inference-kernels) (5)
- [Embedded Vector & Hybrid Retrieval](#embedded-vector-hybrid-retrieval) (5)
- [WebGPU & Browser Wasm Runtimes](#webgpu-browser-wasm-runtimes) (2)
- [Local-First Sync, CRDTs & Edge State](#local-first-sync-crdts-edge-state) (3)
- [On-Device Speech & Vision-Language](#on-device-speech-vision-language) (3)
- [Privacy-First Local Dev & CI Agents](#privacy-first-local-dev-ci-agents) (2)

## Quantized Inference Kernels

| Project | Status | Language / License | RAM & Targets | Notes |
| :--- | :---: | :---: | :--- | :--- |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | `active` | `C/C++` / `MIT` | `<4GB-RAM` · `CPU-SIMD`, `Apple-Silicon`, `RPi5`, `CUDA/Vulkan` | Reference GGUF quantized LLM/VLM runtime with hand-tuned ARM NEON, AVX-512, Metal, and Vulkan kernels. |
| [baremetal-int4](https://github.com/krishivmshah-source/baremetal-int4) | `active` | `Rust` / `MIT` | `<100MB` · `CPU-SIMD`, `RPi5`, `Apple-Silicon` | Zero-dependency std Rust Group-32 Activation-Aware Q4_AWQ Vision-Language micro-inference runner (+20.8 dB outlier SQNR, 6.4x compression). |
| [candle](https://github.com/huggingface/candle) | `active` | `Rust` / `Apache-2.0` | `<1GB-RAM` · `CPU-SIMD`, `WebAssembly`, `CUDA`, `Apple-Silicon` | Minimalist Rust tensor and serverless/Wasm inference framework eliminating heavy Python runtime overhead. |
| [mlx](https://github.com/ml-explore/mlx) | `active` | `C++/Python` / `MIT` | `<4GB-RAM` · `Apple-Silicon` | Unified-memory array framework eliminating CPU-to-GPU buffer copies on Apple M-series SoCs. |
| [burn](https://github.com/tracel-ai/burn) | `active` | `Rust` / `Apache-2.0` | `<1GB-RAM` · `WebGPU`, `CPU-SIMD`, `Vulkan` | Backend-agnostic Rust deep learning runtime compiling custom fused kernels to WebGPU, Metal, and NdArray. |

## Embedded Vector & Hybrid Retrieval

| Project | Status | Language / License | RAM & Targets | Notes |
| :--- | :---: | :---: | :--- | :--- |
| [sqlite-vec](https://github.com/asg017/sqlite-vec) | `active` | `C` / `MIT` | `<100MB` · `CPU-SIMD`, `RPi5`, `WebAssembly` | Zero-dependency pure-C SQLite extension for float, int8, and binary-quantized vector search anywhere SQLite runs. |
| [build-your-own-hybrid-rag](https://github.com/krishivmshah-source/build-your-own-hybrid-rag) | `active` | `Rust/Python` / `MIT` | `<100MB` · `CPU-SIMD`, `RPi5` | Zero-crate hybrid local RAG engine implementing AST-boundary chunking, LEB128 varint BM25+ with MaxScore, HNSW, and RRF. |
| [usearch](https://github.com/unum-cloud/usearch) | `active` | `C++/Rust` / `Apache-2.0` | `<100MB` · `CPU-SIMD`, `RPi5` | Single-header SimSIMD-accelerated HNSW engine supporting f16, i8, and single-bit Hamming quantization. |
| [tantivy](https://github.com/quickwit-oss/tantivy) | `mature` | `Rust` / `MIT` | `<100MB` · `CPU-SIMD` | Lucene-inspired memory-mapped full-text BM25 search library in Rust with SIMD bitpacking and WAND pruning. |
| [lancedb](https://github.com/lancedb/lancedb) | `active` | `Rust` / `Apache-2.0` | `<1GB-RAM` · `CPU-SIMD`, `Apple-Silicon` | Disk-native columnar Lance format pairing IVF-PQ/HNSW vector search with zero-copy Arrow scans. |

## WebGPU & Browser Wasm Runtimes

| Project | Status | Language / License | RAM & Targets | Notes |
| :--- | :---: | :---: | :--- | :--- |
| [web-llm](https://github.com/mlc-ai/web-llm) | `active` | `TypeScript/C++` / `Apache-2.0` | `<4GB-RAM` · `WebGPU`, `WebAssembly` | In-browser MLC/TVM WebGPU shader execution delivering native-class token throughput with zero server egress. |
| [transformers.js](https://github.com/huggingface/transformers.js) | `active` | `TypeScript` / `Apache-2.0` | `<1GB-RAM` · `WebGPU`, `WebAssembly` | ONNX Runtime Web bindings running quantized embeddings, Whisper, and small VLMs inside browser workers. |

## Local-First Sync, CRDTs & Edge State

| Project | Status | Language / License | RAM & Targets | Notes |
| :--- | :---: | :---: | :--- | :--- |
| [automerge](https://github.com/automerge/automerge) | `mature` | `Rust` / `MIT` | `<100MB` · `CPU-SIMD`, `WebAssembly` | Columnar compressed JSON CRDT engine in Rust with Wasm bindings for offline-first collaborative AI workspaces. |
| [loro](https://github.com/loro-dev/loro) | `active` | `Rust` / `MIT` | `<100MB` · `CPU-SIMD`, `WebAssembly` | Replayable Event-Graph Walker (Eg-walker) CRDT supporting fast Git-like time-travel branching for local documents. |
| [gistdb](https://github.com/krishivmshah-source/gistdb) | `active` | `Python` / `MIT` | `<100MB` · `CPU-SIMD`, `RPi5` | Serverless MVCC sharded encrypted database piggybacking on GitHub Gists, zero-quota HTTP 304 ETags, and HLC CRDT merges. |

## On-Device Speech & Vision-Language

| Project | Status | Language / License | RAM & Targets | Notes |
| :--- | :---: | :---: | :--- | :--- |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | `active` | `C/C++` / `MIT` | `<1GB-RAM` · `CPU-SIMD`, `Apple-Silicon`, `RPi5` | Plain C/C++ quantized Whisper ASR runtime capable of real-time streaming transcription on SBCs and laptops. |
| [moondream](https://github.com/vikhyat/moondream) | `active` | `Python` / `Apache-2.0` | `<4GB-RAM` · `CPU-SIMD`, `Apple-Silicon`, `RPi5` | Compact sub-2B Vision-Language architecture engineered for real-time edge OCR, UI grounding, and visual QA. |
| [piper](https://github.com/rhasspy/piper) | `archived` | `C++/Python` / `MIT` | `<100MB` · `CPU-SIMD`, `RPi5` | Fast VITS neural text-to-speech optimized for Raspberry Pi 4/5 (upstream repo archived; forks continue under OHF-Voice). |

## Privacy-First Local Dev & CI Agents

| Project | Status | Language / License | RAM & Targets | Notes |
| :--- | :---: | :---: | :--- | :--- |
| [aider](https://github.com/Aider-AI/aider) | `active` | `Python` / `Apache-2.0` | `<1GB-RAM` · `CPU-SIMD`, `Apple-Silicon` | Terminal pair-programming CLI using tree-sitter repository maps and unified diff editing compatible with local Ollama models. |
| [dockopsy](https://github.com/krishivmshah-source/dockopsy) | `active` | `Python` / `MIT` | `<100MB` · `CPU-SIMD`, `RPi5` | Zero-dependency privacy-first CLI forensics agent that scrubs secrets, builds Dockerfile stage DAGs, and patches BuildKit failures. |

## Updating

Edit `registry/projects.toml`, then rebuild `README.md` and `assets/ecosystem-breakdown.svg`:

```bash
python3 tools/build_directory.py
python3 tools/build_directory.py --check
python3 -m unittest discover -s tests -v
```

## License

MIT
