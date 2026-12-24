from market_making.strategies.base import MarketMakingStrategy
class BaselineMarketMaker(MarketMakingStrategy):
    def __init__(self,half_spread_ticks:int=2,inventory_skew:float=0.05):
        self.half_spread_ticks=half_spread_ticks; self.inventory_skew=inventory_skew
    def quote(self,state): raise NotImplementedError('Define state/quote contract before implementation')
