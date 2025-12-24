
total_sum = 0
count = 0
print("\n--- Расчет последовательности чисел ---")
print("Для завершения ввода введите 0.")
try:
    current_number = int(input("Введите число: "))
except ValueError:
    print("Ошибка ввода. Начинайте ввод с целого числа.")
    exit()
while current_number != 0:
    total_sum += current_number
    count += 1
    try:
        current_number = int(input("Введите число: "))
    except ValueError:
        print("Ошибка: Введено нецелое число. Ввод последовательности остановлен.")
        break
print("\n--- Результаты ---")
print(f"а) Сумма всех чисел последовательности: {total_sum}")
print(f"б) Количество всех чисел последовательности: {count}")