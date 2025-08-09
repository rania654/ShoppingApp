import tkinter as tk
from tkinter import messagebox

class ShoppingCartApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Shopping Cart")
        self.configure(bg="#6a0dad")
        self.geometry("400x450")

        # Entry + Spinbox
        self.label = tk.Label(self, text="Item:", bg="#6a0dad", fg="white")
        self.label.pack(anchor="w",pady=5,padx=5)
        self.item_entry = tk.Entry(self, width=25)
        self.item_entry.pack(anchor="w",pady=5,padx=15)
        self.label2 = tk.Label(self, text="Quantity:", bg="#6a0dad", fg="white")
        self.label2.pack(anchor="w",pady=10,padx=5)
        self.qty_spin = tk.Spinbox(self, from_=1, to=99, width=5)
        self.qty_spin.pack(anchor="w",pady=10,padx=15)

        # Add Button
        self.button = tk.Button(self, text="Add", command=self.add_to_cart,
                  bg="#e6e6fa")
        self.button.pack(pady=10)

        # Cart Listbox
        self.label3 = tk.Label(self, text="Cart:", bg="#6a0dad", fg="white")
        self.label3.pack(anchor="w", padx=20)
        self.cart = tk.Listbox(self, height=8)
        self.cart.pack(fill="x", padx=20)

        # Discounts
        self.d10 = tk.BooleanVar()
        self.fs = tk.BooleanVar()
        self.checkbutton = tk.Checkbutton(self, text="10% Off", var=self.d10, bg="#6a0dad")
        self.checkbutton.pack(anchor="w", padx=20, pady=(10,0))
        self.checkbutton2 = tk.Checkbutton(self, text="Free Shipping", var=self.fs, bg="#6a0dad")
        self.checkbutton2.pack(anchor="w", padx=20)

        # Checkout
        self.button2 = tk.Button(self, text="Checkout", command=self.checkout, bg="#e6e6fa")
        self.button2.pack(pady=20)

    def add_to_cart(self):
        name = self.item_entry.get().strip()
        if not name:
            return messagebox.showwarning("Oops", "Enter an item.")
        self.cart.insert("end", f"{name} x{self.qty_spin.get()}")
        self.item_entry.delete(0, "end")
        self.qty_spin.delete(0, "end")
        self.qty_spin.insert(0, "1")

    def checkout(self):
        items = self.cart.get(0, "end")
        if not items:
            return messagebox.showwarning("Empty", "Cart is empty.")
        # Build the order summary
        summary = "Your Order:\n" + "\n".join(items)
        summary += f"\n\n10% Off: {'Yes' if self.d10.get() else 'No'}"
        summary += f"\nFree Ship: {'Yes' if self.fs.get() else 'No'}"
        # Show it
        messagebox.showinfo("Checkout Summary", summary)
        # Reset the cart
        self.cart.delete(0, "end")
        self.d10.set(False)
        self.fs.set(False)

if __name__ == "__main__":
    app = ShoppingCartApp()
    app.mainloop()