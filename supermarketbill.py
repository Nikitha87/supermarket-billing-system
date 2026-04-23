import datetime

# items and prices
items = {
    "rice": 30,
    "sunflower oil": 110,
    "flour": 60,
    "hair oil": 40,
    "paneer": 150,
    "milk": 50
}

cart = []
total_price = 0

print("\n🛒 Welcome to Smart Supermarket")

while True:
    print("\nAvailable Items:")
    for item, price in items.items():
        print(f"{item:15} : Rs {price}")

    choice = input("\nDo you want to buy? (yes/no): ").lower()

    if choice == "no":
        break

    item_name = input("Enter item name: ").lower()

    if item_name in items:
        quantity = int(input("Enter quantity: "))
        price = items[item_name] * quantity

        cart.append((item_name, quantity, price))
        total_price += price

        print(f"✅ {item_name} added | Qty: {quantity} | Price: Rs {price}")

    else:
        print("❌ Item not available")

# 🧾 BILL GENERATION
print("\n" + "="*40)
print("         🧾 SUPERMARKET BILL")
print("="*40)

# Date & Time
now = datetime.datetime.now()
print("Date:", now.strftime("%d-%m-%Y"))
print("Time:", now.strftime("%I:%M %p"))

print("-"*40)
print(f"{'Item':15}{'Qty':5}{'Price':10}")
print("-"*40)

for item, qty, price in cart:
    print(f"{item:15}{qty:<5}{price:<10}")

print("-"*40)

gst = total_price * 0.05
final_amount = total_price + gst

print(f"{'Total':20} Rs {total_price}")
print(f"{'GST (5%)':20} Rs {gst:.2f}")
print(f"{'Final Amount':20} Rs {final_amount:.2f}")

print("="*40)
print("🙏 Thank You! Visit Again")
print("="*40)   
                
                
                          
                                 
                                 
                
                                 
       
       