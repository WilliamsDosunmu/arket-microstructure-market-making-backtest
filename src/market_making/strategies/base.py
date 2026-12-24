from abc import ABC,abstractmethod
class MarketMakingStrategy(ABC):
    @abstractmethod
    def quote(self,state): raise NotImplementedError
