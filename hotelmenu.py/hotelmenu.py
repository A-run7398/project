#define the menu of resturant


menu ={
    "pizza": 20,
    "pasta": 40,
    "burger": 50,
    "salad": 10,
    "coffee": 60
}
#greet
print("Welcome to our restaurant!")
print("pizza: 20\n pasta: 40\n burger: 50\n salad: 10\n coffee: 60")

order_total = 0
#80 + 70 = 150

item_1 = input("enter the name of item you want to order = ")

if item_1 in menu:
    order_total += menu[item_1] #0 + 50
    print(f"your item {item_1} is added to the cart")

else:
    print(f"sorry {item_1} is not available")


    another_order = input("do you wnt to add another item(yes/no)")
    if another_order == "yes":
        item_2 = input("enter the name of item you want to order = ")
        if item_2 in menu:
            order_total += menu[item_2] #50 + 40
            print(f"your item {item_2} is added to the cart")
        else:
            print(f"sorry {item_2} is not available")


print(f"your total order is {order_total}")