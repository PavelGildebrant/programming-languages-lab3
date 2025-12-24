data_list = [10.5, 0.0, 5.2, 0.0, 2.3]
if len(data_list) == 0:
    print("Список пуст.")
    exit()
total_sum = sum(data_list)
count = len(data_list)
average = total_sum / count
print("\n--- Результаты  ---")
print("Исходный список:", data_list)
print(f"Среднее арифметическое: {average:.3f}")
for i in range(count):
    if data_list[i] == 0.0:
        data_list[i] = average
print("Преобразованный список (нули заменены):", data_list)