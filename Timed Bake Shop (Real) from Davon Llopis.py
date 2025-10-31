menu = {
    1: ("Muffin", 5.95),
    2: ("King Cake Slice", 4.95),
    3: ("Croissant", 3.75),
    4: ("Scone", 3.75)
}

TAX_RATE = 0.0945
orders = {}

# Header for menu

print("Boudreaux & Thibodeaux's Bakery")
print("-" * 35)

# Showing the menu

for k, (name, price) in menu.items():
    print(f"{k}. {name}: ${price:.2f}")
    print("-" * 35)

# Looping

while True:
    choice = input("What would you like to order? Type appropriate number of the menu item or DONE when order is complete:") .strip()

    if choice.upper() == "DONE":
        break

    if not choice.isdigit() or int(choice) not in menu:
        print("I'm sorry, that is not an appropriate response.")
        continue
    quty_str = input("How many of that item  would you like to order? ").strip()
    if not quty_str.isdigit() or int(quty_str) <= 0:
        print("I'm sorry, that is not an appropriate response.")
        continue

    idx = int(choice)
    qty = int(quty_str)
    name, price = menu[idx]
    orders[idx] = orders.get(idx, 0) + qty
    print(f"You have ordered {qty} {name.lower()}(s) for ${price:.2f} each\n")

# Adding up everything incudling taxes

subtotal = sum(menu[i][1] * q for i, q in orders.items())
tax = subtotal * TAX_RATE
total = subtotal + tax

print("-" * 40)
print(f"Your total is ${total:.2f}")


