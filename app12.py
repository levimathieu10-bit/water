import tkinter as tk
from tkinter import ttk, messagebox

class CafeOrderMenu:
    def __init__(self, root):
        self.root = root
        self.root.title("Cafe Order Menu")
        self.menu_items = {
            "Hot Chocolate": 2.5,
            "Tea": 2.0,
            "Pancakes": 4.5,
            "Croissant": 3.0
        }
        self.exchange_rate = 82  # USD to INR
        self.setup_background(root)

        # Create the main frame
        frame = ttk.Frame(root, padding="10")
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        ttk.Label(frame, text="Cafe Order Menu", font=("Impact", 16)).grid(
            row=0, columnspan=3, padx=10, pady=10)

        self.menu_labels = {}
        self.menu_quantities = {}

        # Currency selector
        self.currency_var = tk.StringVar()

        # Create menu item labels and entry fields
        for i, (item, price) in enumerate(self.menu_items.items(), start=1):
            label = ttk.Label(frame, text=f"{item}: ${price:.2f}")
            label.grid(row=i, column=0, padx=10, pady=5)
            self.menu_labels[item] = label

            quantity_entry = ttk.Entry(frame, width=5)
            quantity_entry.grid(row=i, column=1, padx=10, pady=5)
            self.menu_quantities[item] = quantity_entry

        # Currency dropdown
        ttk.Label(frame, text="Currency:", font=("Arial", 12)).grid(
            row=len(self.menu_items) + 1, column=0, padx=10, pady=5)

        currency_dropdown = ttk.Combobox(
            frame,
            textvariable=self.currency_var,
            state="readonly",
            width=18,
            values=('USD', 'INR')
        )
        currency_dropdown.grid(
            row=len(self.menu_items) + 1, column=1, padx=10, pady=5)
        currency_dropdown.current(0)

        self.currency_var.trace('w', self.update_menu_prices)

        # Place order button
        order_button = ttk.Button(frame, text="Place Order", command=self.place_order)
        order_button.grid(row=len(self.menu_items) + 2, columnspan=3, padx=10, pady=10)

    def setup_background(self, root):
        try:
            bg_width, bg_height = 800, 600
            self.canvas = tk.Canvas(root, width=bg_width, height=bg_height)
            self.canvas.pack()
            self.original_image = tk.PhotoImage(file="background.png")
            self.background_image = self.original_image.subsample(
                max(1, self.original_image.width() // bg_width),
                max(1, self.original_image.height() // bg_height)
            )
            self.canvas.create_image(0, 0, anchor=tk.NW, image=self.background_image)
        except Exception as e:
            print("Background image not loaded:", e)

    def update_menu_prices(self, *args):
        currency = self.currency_var.get()
        symbol = "₹" if currency == "INR" else "$"
        rate = self.exchange_rate if currency == "INR" else 1

        for item, label in self.menu_labels.items():
            price = self.menu_items[item] * rate
            label.config(text=f"{item}: {symbol}{price:.2f}")

    def place_order(self):
        total_cost = 0
        order_summary = "Order Summary:\n"
        currency = self.currency_var.get()
        symbol = "₹" if currency == "INR" else "$"
        rate = self.exchange_rate if currency == "INR" else 1

        for item, entry in self.menu_quantities.items():
            quantity = entry.get()
            if quantity.isdigit():
                quantity = int(quantity)
                if quantity > 0:
                    price = self.menu_items[item] * rate
                    cost = quantity * price
                    total_cost += cost
                    order_summary += f"{item}: {quantity} x {symbol}{price:.2f} = {symbol}{cost:.2f}\n"

        if total_cost > 0:
            order_summary += f"\nTotal Cost: {symbol}{total_cost:.2f}"
            messagebox.showinfo("Order Placed", order_summary)
        else:
            messagebox.showerror("Error", "Please order at least one item.")


# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = CafeOrderMenu(root)
    root.geometry("800x600")
    root.mainloop()
