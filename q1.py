Inventory ={
    "Tomatoes": {"stock": 150, "price_per_unit": 5.0},
    "Onions": {"stock": 80, "price_per_unit": 3.5},
    "Garden Eggs": {"stock": 200, "price_per_unit": 1.0} 
}
print(Inventory)




Transaction_count = []

while True:
    print("1. Tomatoes")
    print("2. Onions")
    print("3. Garden Eggs")
    print("4. exit")

    choice = input("Enter item name to purchase(Tomatoes, Onions,Garden Eggs): ")
    if choice == "exit" :
        print("Closing sales. Total transactions completed")
        break
    elif choice == "Tomatoes" or choice == "Onions" or choice == "Garden Eggs":
        quantity=int(input("Enter quantity to buy: "))

        stock = Inventory[choice]["stock"]
        price = Inventory[choice]["price_per_unit"]

        if quantity > stock:
            print(f"Sorry, only {stock} units of {choice} remaining")
        else:
            cost = quantity * price
            Inventory[choice]["stock"] = stock - quantity
            Transaction_count.append(choice)
            print(f"Sale successful! Cost: GHS{cost:.2f}. {Inventory[choice]["stock"]} units of {choice}")
    else:
        print("Item not found in stock. Check spelling")


