# Advanced labs
Python 3.10+. Optional dependencies: `pip install pillow qdrant-client torch`.
- multimodal: `python labs/multimodal/main.py image.png` (image statistics only; no audio or model fusion).
- agentic-rag and multi-agent: run main.py; deterministic demonstrations, no LLM.
- vector-db: run main.py for local in-memory Qdrant.
- lora: run main.py for toy low-rank training; not QLoRA or pretrained model fine-tuning.
- ai-coding: `python labs/ai-coding/main.py labs/api/main.py` (static AST check, no automatic repair).
- rust: `cargo test --manifest-path labs/rust/Cargo.toml`.
- wasm: install WABT, run `wat2wasm labs/wasm/add.wat -o labs/wasm/add.wasm`, serve directory with `python -m http.server` and open index.html.
- deploy: from repo root `docker build -f labs/deploy/Dockerfile -t frontier-api:local .`; `docker run -p 8000:8000 frontier-api:local`. For local Kubernetes, load image into cluster first, then `kubectl apply -f labs/deploy/kubernetes.yaml` and `kubectl port-forward service/frontier-api 8000:8000`.
- CI runs selected smoke tests, not deployment. Examples are educational and not production-ready.
