import heapq
import tempfile
from pathlib import Path

def external_sort(numbers, chunk_size):
    with tempfile.TemporaryDirectory() as directory:
        first = Path(directory) / "first.txt"
        second = Path(directory) / "second.txt"
        merged = Path(directory) / "merged.txt"

        with first.open("w", encoding="utf-8") as first_file, second.open("w", encoding="utf-8") as second_file:
            for index in range(0, len(numbers), chunk_size):
                run = sorted(numbers[index:index + chunk_size])
                target = first_file if (index // chunk_size) % 2 == 0 else second_file
                target.write(" ".join(map(str, run)) + "\n")

        while True:
            with first.open(encoding="utf-8") as first_file, second.open(encoding="utf-8") as second_file, merged.open("w", encoding="utf-8") as output:
                while True:
                    first_run = first_file.readline()
                    second_run = second_file.readline()
                    if not first_run and not second_run:
                        break
                    output.write(" ".join(map(str, heapq.merge(
                        list(map(int, first_run.split())) if first_run else [],
                        list(map(int, second_run.split())) if second_run else []
                    ))) + "\n")

            runs = merged.read_text(encoding="utf-8").splitlines()
            if len(runs) <= 1:
                return list(map(int, runs[0].split())) if runs else []
            with first.open("w", encoding="utf-8") as first_file, second.open("w", encoding="utf-8") as second_file:
                for index, run in enumerate(runs):
                    target = first_file if index % 2 == 0 else second_file
                    target.write(run + "\n")

input_numbers = list(map(int, input("Введите числа через пробел: ").split()))
part_size = int(input("Введите размер части: "))
if part_size < 1:
    print("Размер части должен быть положительным")
else:
    print("Отсортированный массив:", *external_sort(input_numbers, part_size))
