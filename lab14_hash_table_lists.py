import re


def hash_word(word, size):
    return sum(map(ord, word)) % size


input_file = input("Введите имя входного файла: ")
output_file = input("Введите имя результирующего файла: ")
with open(input_file, encoding="utf-8") as file:
    words = re.findall(r"\w+", file.read().lower(), flags=re.UNICODE)

size = max(1, len(set(words)))
table = [[] for _ in range(size)]
for word in words:
    index = hash_word(word, size)
    if word not in table[index]:
        table[index].append(word)

with open(output_file, "w", encoding="utf-8") as file:
    for index, bucket in enumerate(table):
        file.write(f"{index}: {', '.join(bucket) if bucket else '-'}\n")
