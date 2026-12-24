from collections.abc import Iterable
from market_making.orderbook.book import LimitOrderBook
def replay(events: Iterable, book: LimitOrderBook | None=None) -> LimitOrderBook:
    book=book or LimitOrderBook()
    for event in events: book.apply(event)
    return book
