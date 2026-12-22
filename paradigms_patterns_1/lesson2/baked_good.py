from abc import ABC, abstractmethod


class BakedGood(ABC):
    def __init__(self, flav, date_baked):
        self.flav = flav
        self.date_baked = date_baked

    @abstractmethod
    def expire(self):
        pass

class Pie(BakedGood):
    def __init__(self, flavor, date_baked, crust_style):
        super().__init__(flavor, date_baked)
        self.crust_style = crust_style

    def expire(self):
        print("called expire()")

#b = BakedGood('fig', 'today')
p = Pie('fig', 'today', 'cut')
p.expire()

# Earlier test: BakedGood cannot be instantiated directly.
# b = BakedGood('fig', 'today')

p = Pie('fig', 'today', 'cut')
p.expire()

print(isinstance(p, Pie))
print(isinstance(p, BakedGood))