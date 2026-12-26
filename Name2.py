inventory = {"яблука": 5, "банани": 5, "полуниця": 5}

def update_inventory(product, quantity):

    new_quantity = inventory.get(product, 0) + quantity
    if new_quantity < 0:
        print("Помилка: на складі немає стільки продукту.")
    else:
        inventory[product] = new_quantity

while True:
    print("Склад:", inventory)
    product = input("Назва продукту (Enter - завершити): ").strip().lower()
    if not product:
        break
    try:
        quantity = int(input("Кількість (+ додати, - видалити): "))
    except ValueError:
        print("Помилка: введіть ціле число.")
        continue
    update_inventory(product, quantity)

low_stock = [product for product, quantity in inventory.items() if quantity < 5]
print("Продукти, яких менше ніж 5:", low_stock)