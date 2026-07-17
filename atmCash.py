# ATM Cash Dispenser

print("=== ATM Cash Dispenser ===")
print("Dispensing cash for customers one at a time.\n")

notes = [100, 50, 20, 10, 5, 1]
customers_served = 0
total_dispensed = 0
log = []   # stores each customer's note breakdown for the daily report

# Outer while loop — runs once per customer
serving = True
while serving:

    name = input("Enter customer name: ")
    amount = int(input(f"Hello {name}! Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid amount. Please enter a positive number.\n")
        continue

    print(f"\nDispensing {amount} units for {name}:")
    print("-" * 30)

    remaining = amount
    i = 0
    used = {}

    # Inner while loop — breaks amount into notes
    while i < len(notes):
        count = remaining // notes[i]
        if count > 0:
            print(f"  {count}  x  {notes[i]}-unit note(s)  =  {count * notes[i]}")
            used[notes[i]] = count
            remaining -= count * notes[i]
        i += 1

    customers_served += 1
    total_dispensed += amount
    log.append({"name": name, "used": used})
    print(f"Transaction complete! Please collect your cash, {name}.\n")

    again = input("Next customer? (yes / no): ").strip().lower()
    if again != "yes":
        serving = False

# Outer for loop — goes through each denomination
print("\n=== Daily Denomination Report ===")
for note in notes:
    total_notes = 0
    # Inner for loop — checks every customer's usage of this denomination
    for entry in log:
        total_notes += entry["used"].get(note, 0)
    if total_notes > 0:
        print(f"  {note}-unit notes dispensed today : {total_notes}")

print(f"\nCustomers served : {customers_served}")
print(f"Total dispensed  : {total_dispensed} units")
print("ATM session closed. Goodbye!")





#inventory count
# Inventory Stock Counter
 
print("=== Inventory Stock Counter ===")
print("Counting stock for products one at a time.")
 
box_sizes = [50, 20, 10, 5, 1]
products_counted = 0
total_items = 0
log = []   # stores each product's box breakdown for the final report
 
# Outer while loop — runs once per product
counting = True
while counting:
 
    product_name = input("Enter product name: ")
    quantity = int(input(f"Enter total quantity for {product_name}: "))
 
    if quantity <= 0:
        print("Invalid quantity. Please enter a positive number.")
        continue
 
    print(f"Packing {quantity} items of {product_name}:")
    print("-" * 30)
 
    remaining = quantity
    i = 0
    used = {}
 
    # Inner while loop — breaks quantity into box sizes
    while i < len(box_sizes):
        count = remaining // box_sizes[i]
        if count > 0:
            print(f"  {count} box(es) of {box_sizes[i]} items = {count * box_sizes[i]}")
            used[box_sizes[i]] = count
            remaining -= count * box_sizes[i]
        i += 1
 
    products_counted += 1
    total_items += quantity
    log.append({"product": product_name, "used": used})
 
    print(f"Stock counted successfully for {product_name}.")
 
    again = input("Add another product? (yes / no): ").strip().lower()
    if again != "yes":
        counting = False
 
# Outer for loop — goes through each box size
print("=== Final Box Size Report ===")
for box in box_sizes:
    total_boxes = 0
 
    # Inner for loop — checks every product's usage of this box size
    for entry in log:
        total_boxes += entry["used"].get(box, 0)
 
    if total_boxes > 0:
        print(f"  {box}-item boxes used today : {total_boxes}")
 
print(f"Products counted : {products_counted}")
print(f"Total items      : {total_items}")
print("Inventory counting complete!")