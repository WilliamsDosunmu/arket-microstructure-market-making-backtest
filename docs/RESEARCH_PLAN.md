# Research plan

1. Specification: choose venue/instrument and licensed data; identify L1/L2/L3, event semantics, timestamps, sequence rules, tick/lot sizes and sessions.
2. Data/book: normalize add/modify/cancel/trade events; replay book; validate depth, sequence and snapshots.
3. Microstructure: estimate spread/depth distributions, OFI, impact, signed markouts, queue ahead and fill calibration.
4. Execution: simulate order/cancel latency, priority, partial fills, queue depletion, maker/taker fees and slippage.
5. Strategies: fixed-spread, inventory-skewed and Avellaneda-Stoikov-style comparator.
6. Backtest: event-driven simulation, portfolio accounting, cost decomposition and benchmarks.
7. Robustness: walk-forward/out-of-sample tests and sensitivity to latency, fees, queue assumptions, quote width and inventory limits.

Acceptance gates: documented data provenance, replay tests, statistical diagnostics, no-lookahead checks, complete costs and reproducible run metadata. Report negative as well as positive findings.
