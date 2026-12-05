class Car:
    def __init__(self, make, model, sticker_price):
        self._make = make
        self._model = model
        self._sticker_price = sticker_price

    def make(self):
        return self._make

    def model(self):
        return self._model

    def sticker_price(self):
        return self._sticker_price

    def discount_price(self):
        return 0.90 * self._sticker_price


class Sportcar(Car):
    def __init__(self, make, model, sticker_price):
        super().__init__(make, model, sticker_price)
        self.wheels_option = 'N'
        self.engine_option = 'N'
        self.interior_option = 'N'

    def SportWheels(self, value):
        self.wheels_option = value.upper()

    def SportEngine(self, value):
        self.engine_option = value.upper()

    def SportInterior(self, value):
        self.interior_option = value.upper()

    def updated_price(self):
        price = self.discount_price()

        if self.wheels_option == 'Y':
            price += 1000.00

        if self.engine_option == 'Y':
            price += 3000.00

        if self.interior_option == 'Y':
            price += 2000.00

        return price


# Instantiate two Car objects
car1 = Car("Toyota", "Camry", 30000.00)
car2 = Car("Honda", "Civic", 25000.00)

print("=== Standard Cars ===")
for car in (car1, car2):
    print(
        f"Make: {car.make()} | "
        f"Model: {car.model()} | "
        f"Sticker Price: ${car.sticker_price():,.2f} | "
        f"Discount Price: ${car.discount_price():,.2f}"
    )


# Instantiate two Sportcar objects
sportcar1 = Sportcar("Ford", "Mustang", 45000.00)
sportcar2 = Sportcar("Chevrolet", "Corvette", 70000.00)

# All 8 possible combinations
option_combinations = [
    ('N', 'N', 'N'),
    ('Y', 'N', 'N'),
    ('N', 'Y', 'N'),
    ('N', 'N', 'Y'),
    ('Y', 'Y', 'N'),
    ('Y', 'N', 'Y'),
    ('N', 'Y', 'Y'),
    ('Y', 'Y', 'Y')
]

print("\n=== Sportcars (All Option Combinations) ===")

for scar in (sportcar1, sportcar2):
    print(
        f"\n{scar.make()} {scar.model()} "
        f"(Sticker: ${scar.sticker_price():,.2f} | "
        f"Base Discount Price: ${scar.discount_price():,.2f})"
    )
    print("-" * 70)

    for wheels, engine, interior in option_combinations:
        scar.SportWheels(wheels)
        scar.SportEngine(engine)
        scar.SportInterior(interior)

        print(
            f"SportWheels: {wheels} | "
            f"SportEngine: {engine} | "
            f"SportInterior: {interior} "
            f"--> Updated Price: ${scar.updated_price():,.2f}"
        )