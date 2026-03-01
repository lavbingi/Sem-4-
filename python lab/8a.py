class Laptop:
    def __init__(self, price, model):
        self.__price = price
        self.__model = model

    def get_price(self):
        return self.__price

    def set_price(self, price):
        if price > 0:
            self.__price = price

    def get_model(self):
        return self.__model

    def set_model(self, model):
        self.__model = model

# Example
l = Laptop(50000, "Dell Inspiron")
print(l.get_price(), l.get_model())
l.set_price(55000)
print(l.get_price())

