from abc import ABC, abstractmethod


class BakedGood(ABC):
    def __init__(self, flav, date_baked):
        self.flav = flav
        self.date_baked = date_baked

    @abstractmethod
    def expire(self):
        pass