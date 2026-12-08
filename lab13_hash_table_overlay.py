import re


def hash_word(word, size):
    return sum(map(ord, word)) % size


input_file = input("Введите имя входного файла: ")
output_file = input("Введите имя результирующего файла: ")
with open(input_file, encoding="utf-8") as file:
    words = re.findall(r"\w+", file.read().lower(), flags=re.UNICODE)

size = max(1, len(set(words)) * 2 + 1)
table = [None] * size
for word in words:
    index = hash_word(word, size)
    while table[index] is not None and table[index] != word:
        index = (index + 1) % size
    table[index] = word

with open(output_file, "w", encoding="utf-8") as file:
    for index, word in enumerate(table):
        file.write(f"{index}: {word if word is not None else '-'}\n")
