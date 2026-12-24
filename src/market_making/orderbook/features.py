def spread_ticks(best_bid:int,best_ask:int)->int:
    if best_ask<best_bid: raise ValueError('Crossed book')
    return best_ask-best_bid
def order_flow_imbalance(*args,**kwargs): raise NotImplementedError('Specify OFI definition and sampling horizon')
