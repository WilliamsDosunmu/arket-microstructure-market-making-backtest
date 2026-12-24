# Project map

Pipeline: data ingestion -> order book reconstruction -> microstructure estimates -> execution simulation -> strategies -> event-driven backtest -> experiments and reports.

- data/: adapters, canonical schema, validation and provenance.
- orderbook/: event replay, price levels, spread, depth and imbalance.
- microstructure/: impact, OFI, adverse-selection markouts, queue and fills.
- execution/: latency, partial fills, fees, rebates and slippage.
- strategies/: baseline and model-based quoting plus inventory controls.
- backtest/: event simulation, portfolio accounting and metrics.
- tests/: unit, integration, invariant and no-lookahead checks.

Use integer ticks/quantities, preserve exchange sequence numbers, separate observed events from simulated orders, and document venue-specific assumptions.
