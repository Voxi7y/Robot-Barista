import tkinter as tk
from tkinter import ttk, messagebox

# --- Main Window ---
root = tk.Tk()
root.title("Coffee Shop")
root.geometry("450x500")  # slightly smaller window
root.configure(bg="#f5f1ea")

# --- Global state ---
order_items = []

# --- Drinks and their prices ---
coffee_prices = {
    "Black coffee": 2,
    "Espresso": 3,
    "Latte": 4,
    "Cappuccino": 5,
    "Flat white": 7,
    "Frappuccino": 6,
    "Iced coffee": 5
}

coffee_options = list(coffee_prices.keys())

# --- Styles ---
style = ttk.Style()
style.theme_use('clam')
style.configure("Rounded.TButton",
                background="#8b4513",
                foreground="white",
                font=("Helvetica", 14, "bold"),  
                padding=10)
style.map("Rounded.TButton", background=[('active', '#a0522d')])
style.configure("Rounded.TEntry",
                font=("Helvetica", 14),
                padding=5)

# --- Utility ---
def clear_frame(frame):
    for widget in frame.winfo_children():
        widget.destroy()

# --- Step 1: Ask name ---
def ask_name():
    clear_frame(root)
    tk.Label(root, text="Welcome to Coffee Shop!", font=("Helvetica", 18, "bold"), bg="#f5f1ea").pack(pady=20)
    tk.Label(root, text="What's your name?", font=("Helvetica", 14), bg="#f5f1ea").pack(pady=10)
    
    name_entry = ttk.Entry(root, style="Rounded.TEntry", width=20)
    name_entry.pack(pady=10)
    
    ttk.Button(root, text="Next", command=lambda: get_name(name_entry), style="Rounded.TButton").pack(pady=15)

def get_name(entry):
    name = entry.get().strip()
    if not name:
        messagebox.showerror("Error", "Please enter your name")
    else:
        show_order_page(name)

# --- Step 2: Ordering page ---
def show_order_page(name):
    clear_frame(root)
    
    tk.Label(root, text=f"Hello {name}! Add drinks to your order:", font=("Helvetica", 16, "bold"), bg="#f5f1ea").pack(pady=15)
    
    coffee_var = tk.StringVar(value=coffee_options[0])
    coffee_menu = ttk.Combobox(root, textvariable=coffee_var, values=coffee_options, state="readonly", font=("Helvetica", 14))
    coffee_menu.pack(pady=8)
    
    quantity_var = tk.IntVar(value=1)
    quantity_spin = tk.Spinbox(root, from_=1, to=10, textvariable=quantity_var, font=("Helvetica", 14), width=5)
    quantity_spin.pack(pady=8)
    
    order_listbox = tk.Listbox(root, font=("Helvetica", 12), width=35, height=8)
    order_listbox.pack(pady=10)
    
    def add_to_order():
        drink = coffee_var.get()
        quantity = quantity_var.get()
        price = coffee_prices[drink]
        order_items.append({"drink": drink, "quantity": quantity, "price": price})
        order_listbox.insert(tk.END, f"{quantity} x {drink} (£{price} each)")
    
    def finish_order():
        if not order_items:
            messagebox.showerror("Error", "You haven't added any drinks!")
            return
        clear_frame(root)
        total = sum(item['quantity'] * item['price'] for item in order_items)
        summary = f"Thank you, {name}!\n\nYour order:\n"
        for item in order_items:
            summary += f"- {item['quantity']} x {item['drink']} (£{item['price']} each)\n"
        summary += f"\nTotal: £{total}\n\nWe'll have it ready shortly!"
        tk.Label(root, text=summary, font=("Helvetica", 14), bg="#f5f1ea", justify="left").pack(pady=20)
        ttk.Button(root, text="Finish", command=root.destroy, style="Rounded.TButton").pack(pady=15)
    
    ttk.Button(root, text="Add to Order", command=add_to_order, style="Rounded.TButton").pack(pady=5)
    ttk.Button(root, text="Finish Order", command=finish_order, style="Rounded.TButton").pack(pady=5)

# --- Start ---
ask_name()
root.mainloop()


