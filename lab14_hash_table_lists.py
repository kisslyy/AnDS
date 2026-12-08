import re


def hash_word(word, size):
    return sum(map(ord, word)) % size


input_file = input("Введите имя входного файла: ")
output_file = input("Введите имя результирующего файла: ")
with open(input_file, encoding="utf-8") as file:
    input_words = re.findall(r"\w+", file.read().lower(), flags=re.UNICODE)

table_size = max(1, len(set(input_words)))
table = [[] for _ in range(table_size)]
for input_word in input_words:
    index = hash_word(input_word, table_size)
    if input_word not in table[index]:
        table[index].append(input_word)

with open(output_file, "w", encoding="utf-8") as file:
    for index, bucket in enumerate(table):
        file.write(f"{index}: {', '.join(bucket) if bucket else '-'}\n")
