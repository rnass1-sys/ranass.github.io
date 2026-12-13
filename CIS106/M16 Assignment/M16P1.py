import tkinter as tk
from tkinter import messagebox


class Car:
    """Stores basic car information and calculates base discount pricing."""

    def __init__(self, make, model, sticker_price):
        """Initializes a Car object with make, model, and sticker price."""
        self._make = make
        self._model = model
        self._sticker_price = sticker_price

    def getMake(self):
        """Returns the car make."""
        return self._make

    def getModel(self):
        """Returns the car model."""
        return self._model

    def getStickerPrice(self):
        """Returns the original sticker price."""
        return self._sticker_price

    def getDiscountPrice(self):
        """Calculates and returns the 10% discounted base price."""
        return self._sticker_price * 0.90


class Sportcar(Car):
    """Extends Car by adding optional sport upgrade packages."""

    def __init__(self, make, model, sticker_price):
        """Initializes a Sportcar object with default 'N' option flags."""
        super().__init__(make, model, sticker_price)
        self.wheels_option = "N"
        self.engine_option = "N"
        self.interior_option = "N"

    def setSportWheels(self, value):
        """Sets the Sport Wheels option ('Y' or 'N')."""
        self.wheels_option = value

    def setSportEngine(self, value):
        """Sets the Sport Engine option ('Y' or 'N')."""
        self.engine_option = value

    def setSportInterior(self, value):
        """Sets the Sport Interior option ('Y' or 'N')."""
        self.interior_option = value

    def getUpdatedPrice(self):
        """Calculates final price from discount price plus selected upgrades."""
        price = self.getDiscountPrice()

        if self.wheels_option == "Y":
            price += 1000

        if self.engine_option == "Y":
            price += 3000

        if self.interior_option == "Y":
            price += 2000

        return price


def calculate_price():
    """Validates inputs, computes vehicle prices, displays output, and saves to file."""
    try:
        make = entry_make.get().strip()
        model = entry_model.get().strip()
        sticker_price = float(entry_price.get().strip())

        if not make or not model or sticker_price < 0:
            raise ValueError

        car = Sportcar(make, model, sticker_price)

        car.setSportWheels("Y" if wheels_var.get() else "N")
        car.setSportEngine("Y" if engine_var.get() else "N")
        car.setSportInterior("Y" if interior_var.get() else "N")

        discount_price = car.getDiscountPrice()
        updated_price = car.getUpdatedPrice()

        result = (
            f"{'Make:':<16} {car.getMake()}\n"
            f"{'Model:':<16} {car.getModel()}\n"
            f"{'Sticker Price:':<16} ${car.getStickerPrice():>10,.2f}\n"
            f"{'Discount Price:':<16} ${discount_price:>10,.2f}\n"
            f"{'Final Price:':<16} ${updated_price:>10,.2f}"
        )

        result_label.config(text=result)

        
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid Make, Model, and positive Sticker Price.")


# Create GUI window
root = tk.Tk()
root.title("Sport Car Price Calculator")
root.geometry("400x450")

# Labels and Entry Boxes
tk.Label(root, text="Make").pack()
entry_make = tk.Entry(root)
entry_make.pack()

tk.Label(root, text="Model").pack()
entry_model = tk.Entry(root)
entry_model.pack()

tk.Label(root, text="Sticker Price").pack()
entry_price = tk.Entry(root)
entry_price.pack()

# Option Checkboxes
wheels_var = tk.BooleanVar()
engine_var = tk.BooleanVar()
interior_var = tk.BooleanVar()

tk.Checkbutton(root, text="Sport Wheels (+$1000)", variable=wheels_var).pack()

tk.Checkbutton(root, text="Sport Engine (+$3000)", variable=engine_var).pack()

tk.Checkbutton(root, text="Sport Interior (+$2000)", variable=interior_var).pack()

# Calculate Button
tk.Button(root, text="Calculate Price", command=calculate_price).pack(pady=10)

# Results Label
result_label = tk.Label(root, text="", justify="left", font=("Courier", 10))

result_label.pack(pady=10)

root.mainloop()