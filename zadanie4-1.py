try:
    N = int(input("Введите количество элементов массива N: "))
    if N <= 0:
        print("Количество элементов должно быть положительным.")
        exit()
except ValueError:
    print("Ошибка ввода. Введите целое число.")
    exit()
my_list = []
print("Введите элементы массива:")
for i in range(N):
    try:
        element = int(input(f"Элемент {i+1}: "))
        my_list.append(element)
    except ValueError:
        print("Ошибка ввода. Введите целое число. Программа завершена.")
        exit()
max_element = max(my_list)
print("\n--- Результаты Части 1 ---")
print("Максимальный элемент:", max_element)
print("Массив в обратном порядке:", my_list[::-1])