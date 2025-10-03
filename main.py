from pyscript import display, document

# Store Info
store_name = "ADOCAFE"
owner = "Matthew Banaag"
year_founded = 2025

# Menu + Prices
menu_items = ["Espresso", "Cappuccino", "Latte", "Matcha Latte", "Blue Rose Matcha Special", "Water"]
items_price = [120, 150, 180, 200, 250, 20]

# Display Store Info
display(store_name, target="storeName")
display(f"Founded By {owner}", target="ownerName")
display(f"Since {year_founded}", target="yearFounded")

# Display Items in dropdown with price
for i, (item, price) in enumerate(zip(menu_items, items_price), start=1):
    display(f"{item} - ₱{price}", target=f"item{i}")

# Submit Order
def submitOrder(e):
    itemlist = document.getElementById("itemlist")
    selected_index = itemlist.selectedIndex

    name = document.getElementById("name").value
    address = document.getElementById("address").value
    phone = document.getElementById("phone").value

    # Clear outputs
    document.getElementById("name-output").innerHTML = ""
    document.getElementById("item-output").innerHTML = ""
    document.getElementById("address-output").innerHTML = ""
    document.getElementById("phone-output").innerHTML = ""

    # Check if a valid item was selected
    if selected_index == 0:
        display("⚠️ Please select an item from the menu.", target="item-output")
        return

    # Get selected item and price
    item = menu_items[selected_index - 1]
    price = items_price[selected_index - 1]

    # Show outputs
    display(f"Order For: {name}", target="name-output")
    display(f"Item: {item}", target="item-output")
    display(f"Price: ₱{price}", target="item-output")
    display(f"Address: {address}", target="address-output")
    display(f"Phone: {phone}", target="phone-output")