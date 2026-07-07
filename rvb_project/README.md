# RvB: Automating AI System Hardening

This is an industrial-grade, 4000-5000 lines level system implementing automated red-blue teaming for AI safety hardening.

## Architecture
- **Agents**: Red Team (Attacker with Mutators), Blue Team (Defender with Guardrails).
- **Evaluation**: Concurrent evaluator for JSR, FPR, Memory Retention.
- **Persistence**: Async SQLAlchemy (SQLite by default).
- **Server**: FastAPI Web API for control plane.
- **LLM Connectors**: Multi-provider support (OpenAI, Anthropic, Local) with resilience.

## Getting Started
1. `pip install -r requirements.txt`
2. `export OPENAI_API_KEY="..."`
3. CLI Run: `python run_cli.py`
4. API Server: `python run_server.py`
