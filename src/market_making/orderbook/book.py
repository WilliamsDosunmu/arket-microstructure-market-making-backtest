from dataclasses import dataclass, field
@dataclass
class Order:
    order_id:int; side:str; price_ticks:int; quantity:int; timestamp_ns:int; sequence:int
@dataclass
class LimitOrderBook:
    bids:dict[int,list[Order]]=field(default_factory=dict)
    asks:dict[int,list[Order]]=field(default_factory=dict)
    orders:dict[int,Order]=field(default_factory=dict)
    @property
    def best_bid(self): return max(self.bids) if self.bids else None
    @property
    def best_ask(self): return min(self.asks) if self.asks else None
    @property
    def mid_price_ticks(self):
        if self.best_bid is None or self.best_ask is None: return None
        return (self.best_bid+self.best_ask)/2
    def apply(self,event): raise NotImplementedError('Implement venue-specific add/modify/cancel/trade semantics')
