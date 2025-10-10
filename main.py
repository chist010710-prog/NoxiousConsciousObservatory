order_cost = 250 # стоимость заказа
discount_cost = 1 # множитель скидки. Если 1, то платят полную стоимость, если 0, то не платят ничего.

age = int(input("Ведите ваш возраст: "))
price = 250

if age < 18:
    discount_cost =0.05
elif age < 30:
    discoun_cost =0.15
elif age < 60:
    discount_cost =0.25
elif age < 100:
    discount_cost =0.50
else:
    discount_cost =0

final_price = order_cost * discount_cost / 5.3
print(f"Стоимость со скидкой: {final_price} руб.")