import tkinter as tk
from tkinter import messagebox

# Prices
FLAVORS = {
    "Vanilla": 2.5,
    "Chocolate": 3.0,
    "Strawberry": 3.0,
    "Mint": 2.75
}

TOPPINGS = {
    "Sprinkles": 0.5,
    "Nuts": 0.75,
    "Chocolate Chips": 0.6,
    "Whipped Cream": 0.4
}

def calculate_total():
    try:
        quantity = int(quantity_var.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid quantity.")
        return

    flavor = flavor_var.get()
    if not flavor:
        messagebox.showwarning("Missing Flavor", "Please select a flavor.")
        return

    flavor_price = FLAVORS[flavor]
    topping_total = sum(TOPPINGS[t] for t, var in topping_vars.items() if var.get())

    total = (flavor_price + topping_total) * quantity
    result_var.set(f"Total: rs{total:.2f}")
    bill_summary.set(f"{quantity}x {flavor} with {', '.join(t for t, var in topping_vars.items() if var.get())}\nTotal: ${total:.2f}")

def clear_fields():
    flavor_var.set("")
    for var in topping_vars.values():
        var.set(False)
    quantity_var.set("1")
    result_var.set("")
    bill_summary.set("")

# GUI
root = tk.Tk()
root.title("🍦 Ice Cream Shop")

# Flavor Selection
tk.Label(root, text="Choose a Flavor:", font=("Arial", 12)).pack()
flavor_var = tk.StringVar()
for flavor in FLAVORS:
    tk.Radiobutton(root, text=f"{flavor} (${FLAVORS[flavor]:.2f})", variable=flavor_var, value=flavor).pack(anchor="w")

# Toppings
tk.Label(root, text="Add Toppings:", font=("Arial", 12)).pack()
topping_vars = {}
for topping in TOPPINGS:
    var = tk.BooleanVar()
    topping_vars[topping] = var
    tk.Checkbutton(root, text=f"{topping} (+${TOPPINGS[topping]:.2f})", variable=var).pack(anchor="w")

# Quantity
tk.Label(root, text="Quantity:").pack()
quantity_var = tk.StringVar(value="1")
tk.Entry(root, textvariable=quantity_var, width=5).pack()

# Buttons
tk.Button(root, text="Calculate Total", command=calculate_total).pack(pady=5)
tk.Button(root, text="Clear", command=clear_fields).pack(pady=5)

# Output
result_var = tk.StringVar()
tk.Label(root, textvariable=result_var, font=("Arial", 14), fg="green").pack()

bill_summary = tk.StringVar()
tk.Label(root, textvariable=bill_summary, font=("Arial", 10), fg="blue").pack()

# Run
root.mainloop()
