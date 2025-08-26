class PizzaError(Exception):
    def __init__(self, pizza='unknown', message=''):
        super().__init__(message)
        self.pizza = pizza

class TooMuchCheeseError(PizzaError):
    def __init__(self, pizza='unknown', cheese='>100', message=''):
        super().__init__(pizza, message)
        self.cheese = cheese

def make_pizza(pizza, cheese):
    if pizza not in ['Margherita', 'Capricciosa', 'Calzone']:
        raise PizzaError(pizza, "Pizza Tidak Tersedia")
    if cheese > 100:
        raise TooMuchCheeseError(pizza, cheese, "Kebanyakan Keju")
    print("Pizza Siap!")