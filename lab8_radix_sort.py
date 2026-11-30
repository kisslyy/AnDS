def radix_sort(numbers):
    negative = [-number for number in numbers if number < 0]
    positive = [number for number in numbers if number >= 0]

    def sort(values):
        place = 1
        largest = max(values, default=0)
        while largest // place > 0:
            buckets = [[] for _ in range(10)]
            for number in values:
                buckets[number // place % 10].append(number)
            values = [number for bucket in buckets for number in bucket]
            place *= 10
        return values

    return [-number for number in reversed(sort(negative))] + sort(positive)


numbers = list(map(int, input("Введите числа через пробел: ").split()))
print("Отсортированный массив:", *radix_sort(numbers))
