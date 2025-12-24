
try:
    price_per_kg = float(input("Введите цену за 1 кг конфет: "))
except ValueError:
    print("Ошибка: Введено неверное число. Перезапустите программу.")
    exit()

print("\n--- Таблица стоимости конфет ---")


for kg in range(1, 11):
    # 3. Расчет стоимости
    total_cost = price_per_kg * kg

    # 4. Вывод: используем форматированный вывод
    print(f"{kg} кг будет стоить: {total_cost:.2f} руб.")