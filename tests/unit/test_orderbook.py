from market_making.orderbook.book import LimitOrderBook
def test_empty_book_has_no_quotes():
    b=LimitOrderBook(); assert b.best_bid is None and b.best_ask is None and b.mid_price_ticks is None
