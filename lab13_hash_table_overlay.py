import re


def hash_word(word, size):
    return sum(map(ord, word)) % size


input_file = input("Введите имя входного файла: ")
output_file = input("Введите имя результирующего файла: ")
with open(input_file, encoding="utf-8") as file:
    input_words = re.findall(r"\w+", file.read().lower(), flags=re.UNICODE)

table_size = max(1, len(set(input_words)) * 2 + 1)
table = [None] * table_size
for input_word in input_words:
    index = hash_word(input_word, table_size)
    while table[index] is not None and table[index] != input_word:
        index = (index + 1) % table_size
    table[index] = input_word

with open(output_file, "w", encoding="utf-8") as file:
    for index, entry in enumerate(table):
        file.write(f"{index}: {entry if entry is not None else '-'}\n")
