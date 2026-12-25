# Trading AI

An AI-assisted, multi-market analysis platform for cryptocurrency and forex markets.

> **MVP scope:** research and analysis only. No autonomous live trading, exchange order execution, or promise of returns.

## Product direction

Trading AI combines deterministic market-analysis engines with an LLM orchestration layer. Numerical indicators and market facts are computed by code; the language model explains validated results and coordinates tools rather than inventing market data.

## Planned architecture

- **Frontend:** Next.js, TypeScript, TradingView Lightweight Charts
- **Backend:** Python, FastAPI
- **Market engines:** separate crypto and forex data/analysis adapters
- **Shared analysis:** indicators, market structure, data validation, regime and risk context
- **AI layer:** orchestration, tool calling, explanations, output validation
- **Storage:** PostgreSQL (TimescaleDB where time-series storage is useful), Redis
- **Quality:** automated tests, data-quality checks, historical evaluation

## Repository layout

```text
trading-ai/
├── backend/
│   ├── app/
│   │   ├── api/routes/         # HTTP endpoints
│   │   └── main.py             # FastAPI application entry point
│   ├── tests/
│   ├── pyproject.toml
│   └── README.md
├── docs/
│   └── learning/               # Persian, step-by-step project lessons
├── frontend/                   # Planned: Next.js application
├── engines/
│   ├── crypto/
│   ├── forex/
│   ├── indicators/
│   ├── market_structure/
│   └── validation/
├── ai/
│   ├── orchestrator/
│   ├── prompts/
│   ├── explainers/
│   └── validators/
├── backtesting/                # Later milestone; historical evaluation
├── .gitignore
└── README.md
```

## MVP milestones

1. Establish project structure, configuration, and development tooling.
2. Implement market-data interfaces and data freshness/completeness validation.
3. Implement deterministic indicators and multi-timeframe market summaries.
4. Add API endpoints and a dashboard with charts.
5. Add the AI explanation/orchestration layer with evidence-grounded outputs.
6. Add history, tests, and evaluation using out-of-sample historical data.

Backtesting and paper trading are later milestones. Live account connections and order execution are explicitly out of MVP scope and would require separate security, legal, and suitability review.

## Reliability principles

- Never fabricate prices, indicators, timestamps, or source information.
- Validate freshness, completeness, and cross-source discrepancies.
- Abstain or clearly mark uncertainty when data is insufficient.
- Show evidence, data source, and last-updated time alongside analysis.
- Keep calculations deterministic and independently testable.
- Evaluate historical performance with realistic fees and slippage; do not imply guaranteed results.

## Development status

**Step 1 complete:** the initial FastAPI backend scaffold, a process-level health endpoint, a basic automated test, setup instructions, and the first backend learning note are committed.

The health endpoint only confirms that the API process responds. Database, market-data, and analysis-engine health checks are not implemented yet.
