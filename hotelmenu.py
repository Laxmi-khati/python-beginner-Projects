#Define the menu of resturant
menu = {
    "pizza":100,
    "burger":50,
    "cold coffe":90,
    "salad":60,
    "pasta":70,

}

#greet
print("Welcome to Python Restaurant")
print("pizza: Rs100\n burger: 50\n cold coffee:90\n salad:60\n pasta:70\n")

order_total = 0
#100 + 50 = 150

item_1 = input("enter the name of the item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1] #0 + 50
    print(f"Your item {item_1}has been added to your order")

else:
    print(f"order item {item_1} is not available yet")

another_order = input("Do you want to add another item? (Yes/No)")
if another_order == "Yes":
    item_2 = input("enter name of the second item= ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"item{item_2} has been added to order")
    else:
        print(f"Ordered item {item_2} is not availabe!")

print(f"the total amount of items to pay is{order_total}")

print("thankyou for coming")