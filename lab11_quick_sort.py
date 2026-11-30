def quick_sort(numbers):
    if len(numbers) < 2:
        return numbers

    pivot = numbers[len(numbers) // 2]
    less = [number for number in numbers if number < pivot]
    equal = [number for number in numbers if number == pivot]
    greater = [number for number in numbers if number > pivot]
    return quick_sort(less) + equal + quick_sort(greater)


numbers = list(map(int, input("Введите числа через пробел: ").split()))
print("Отсортированный массив:", *quick_sort(numbers))
