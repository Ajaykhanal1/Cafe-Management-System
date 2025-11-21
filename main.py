#In this program we simply make manu dictionary , loop , condition to make project

menu ={
    'Pizza':100,
    'Pasta':50,
    'Burgar':100,
    'Salad':50,
    'Coffee':100
}
print("\n")
print("Welcome to Our Cafe")
print("Menu :")
print("Pizza = RS 100")
print("Pasta = RS 50")
print("Burger = RS 100")
print("Salad = RS 50")
print("Coffee = RS 100")
print("\n")

order_total = 0

num_items =int(input("How many number of Item you want: "))
for i in range(num_items):
    item_name = input(f"Enter the name of the item {i+1} :").capitalize()
    if item_name in menu:
        order_total +=menu[item_name]
        print(f"Your {item_name} has been added.")
    else:
        print(f"{item_name} is not available!")

print(f"Your total amount will be : {order_total}.")
