# Market Microstructure Research & Market-Making Backtest

A Python research framework for limit order book reconstruction, market microstructure estimation, execution modelling and market-making backtesting.

> **Status:** initial scaffold. No market data is bundled and no strategy performance is claimed. Models marked TODO are not yet implemented.

## Research objectives
- Reconstruct a limit order book from timestamped market events.
- Estimate spread, depth, order-flow imbalance, price impact and adverse-selection markouts.
- Model passive queue position and fill probabilities with explicit assumptions.
- Simulate quoting, inventory, latency, fees, rebates and slippage.
- Compare market-making strategies with baselines, ablations and out-of-sample tests.

## Quick start
```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
```

Copy `configs/data.example.yaml` and `configs/backtest.example.yaml` to local working copies and configure them. Never commit licensed/raw market data, credentials or API tokens.

## Research integrity
- Record data source, venue, instrument, feed type, licence, timezone and schema.
- Use integer ticks and quantities internally where possible.
- Preserve exchange timestamps and sequence numbers.
- Use chronological train/validation/test splits; never shuffle time-series data.
- Include fees, latency, partial fills and queue assumptions in backtests.
- Distinguish L2 market-by-price from L3 market-by-order data. L2 does not reveal exact individual FIFO queue position.
- Report gross and net P&L separately, and include negative results and limitations.

See [PROJECT_MAP.md](docs/PROJECT_MAP.md), [RESEARCH_PLAN.md](docs/RESEARCH_PLAN.md) and [DATA_DICTIONARY.md](docs/DATA_DICTIONARY.md).
