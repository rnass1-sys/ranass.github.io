import tkinter as tk
from tkinter import messagebox


class Car:
    """Stores basic car information."""

    def __init__(self, make, model, sticker_price):
        self._make = make
        self._model = model
        self._sticker_price = sticker_price

    def getMake(self):
        return self._make

    def getModel(self):
        return self._model

    def getStickerPrice(self):
        return self._sticker_price

    def getDiscountPrice(self):
        return self._sticker_price * 0.90


class Sportcar(Car):
    """Represents a sport car with upgrade options."""

    def __init__(self, make, model, sticker_price):
        super().__init__(make, model, sticker_price)
        self.wheels_option = "N"
        self.engine_option = "N"
        self.interior_option = "N"

    def setSportWheels(self, value):
        self.wheels_option = value

    def setSportEngine(self, value):
        self.engine_option = value

    def setSportInterior(self, value):
        self.interior_option = value

    def getUpdatedPrice(self):
        price = self.getDiscountPrice()

        if self.wheels_option == "Y":
            price += 1000

        if self.engine_option == "Y":
            price += 3000

        if self.interior_option == "Y":
            price += 2000

        return price


def calculatePrice():
    """Calculate prices, display results, and save to file."""

    try:
        make = makeEntry.get().strip()
        model = modelEntry.get().strip()
        stickerPrice = float(priceEntry.get())

        car = Sportcar(make, model, stickerPrice)

        car.setSportWheels("Y" if wheelsVar.get() else "N")
        car.setSportEngine("Y" if engineVar.get() else "N")
        car.setSportInterior("Y" if interiorVar.get() else "N")

        discountPrice = car.getDiscountPrice()
        finalPrice = car.getUpdatedPrice()

        result = (
            f"Make: {car.getMake()}\n"
            f"Model: {car.getModel()}\n"
            f"Sticker Price: ${car.getStickerPrice():,.2f}\n"
            f"Discount Price: ${discountPrice:,.2f}\n"
            f"Final Price: ${finalPrice:,.2f}\n"
        )

        resultLabel.config(text=result)

        # Create file if it doesn't exist and append results
        with open("car_results.txt", "a") as file:
            file.write(result)
            file.write("-" * 30 + "\n")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid sticker price.")


# Create window
root = tk.Tk()
root.title("Sport Car Price Calculator")
root.geometry("400x450")

# Make
tk.Label(root, text="Make").pack()
makeEntry = tk.Entry(root)
makeEntry.pack()

# Model
tk.Label(root, text="Model").pack()
modelEntry = tk.Entry(root)
modelEntry.pack()

# Sticker Price
tk.Label(root, text="Sticker Price").pack()
priceEntry = tk.Entry(root)
priceEntry.pack()

# Options
wheelsVar = tk.BooleanVar()
engineVar = tk.BooleanVar()
interiorVar = tk.BooleanVar()

tk.Checkbutton(root, text="Sport Wheels (+$1000)", variable=wheelsVar).pack()

tk.Checkbutton(root, text="Sport Engine (+$3000)", variable=engineVar).pack()

tk.Checkbutton(root, text="Sport Interior (+$2000)", variable=interiorVar).pack()

# Calculate Button
tk.Button(root, text="Calculate Price", command=calculatePrice).pack(pady=10)

# Results Display
resultLabel = tk.Label(root, text="", justify="left")
resultLabel.pack(pady=10)

root.mainloop()