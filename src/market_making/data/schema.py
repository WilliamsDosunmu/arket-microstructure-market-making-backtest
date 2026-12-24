from dataclasses import dataclass
from enum import Enum
class EventType(str, Enum):
    ADD='add'; MODIFY='modify'; CANCEL='cancel'; TRADE='trade'
@dataclass(frozen=True, slots=True)
class MarketEvent:
    timestamp_ns: int
    sequence: int
    event_type: EventType
    order_id: int | None
    side: str | None
    price_ticks: int | None
    quantity: int | None
    trade_id: int | None = None
    def __post_init__(self):
        if self.timestamp_ns < 0 or self.sequence < 0: raise ValueError('Negative timestamp/sequence')
        if self.side not in (None,'buy','sell'): raise ValueError('Invalid side')
        if self.quantity is not None and self.quantity < 0: raise ValueError('Negative quantity')
