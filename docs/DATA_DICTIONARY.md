# Normalized event data dictionary

- timestamp_ns: integer UTC timestamp in nanoseconds (adapt explicitly to source precision).
- sequence: exchange/vendor sequence number.
- event_type: add, modify, cancel or trade.
- order_id: identifier when available (especially important for L3).
- side: buy or sell.
- price_ticks: integer price in instrument ticks.
- quantity: integer shares/lots/contracts.
- trade_id: trade identifier when available.

Record venue, instrument, feed type, vendor, licence, timezone, tick/lot size, session calendar, schema version and download timestamp. L2 market-by-price does not expose individual order IDs or exact FIFO queue position.
