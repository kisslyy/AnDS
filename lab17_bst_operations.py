class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def parse_tree(text):
    index = 0

    def skip_spaces():
        nonlocal index
        while index < len(text) and text[index].isspace():
            index += 1

    def parse_node():
        nonlocal index
        skip_spaces()
        if index == len(text) or text[index] in ",)":
            return None
        start = index
        if text[index] == "-":
            index += 1
        while index < len(text) and text[index].isdigit():
            index += 1
        if start == index or (text[start] == "-" and start + 1 == index):
            raise ValueError("Неверная запись дерева")
        node = Node(int(text[start:index]))
        skip_spaces()
        if index < len(text) and text[index] == "(":
            index += 1
            node.left = parse_node()
            skip_spaces()
            if index == len(text) or text[index] != ",":
                raise ValueError("Неверная запись дерева")
            index += 1
            node.right = parse_node()
            skip_spaces()
            if index == len(text) or text[index] != ")":
                raise ValueError("Неверная запись дерева")
            index += 1
        return node

    root = parse_node()
    skip_spaces()
    if index != len(text):
        raise ValueError("Неверная запись дерева")
    return root


def contains(node, value):
    while node:
        if value == node.value:
            return True
        node = node.left if value < node.value else node.right
    return False


def insert(node, value):
    if node is None:
        return Node(value)
    if value < node.value:
        node.left = insert(node.left, value)
    elif value > node.value:
        node.right = insert(node.right, value)
    return node


def delete(node, value):
    if node is None:
        return None
    if value < node.value:
        node.left = delete(node.left, value)
    elif value > node.value:
        node.right = delete(node.right, value)
    elif node.left is None:
        return node.right
    elif node.right is None:
        return node.left
    else:
        successor = node.right
        while successor.left:
            successor = successor.left
        node.value = successor.value
        node.right = delete(node.right, successor.value)
    return node


def format_tree(node):
    if node is None:
        return ""
    if node.left is None and node.right is None:
        return str(node.value)
    return f"{node.value} ({format_tree(node.left)},{format_tree(node.right)})"


root = parse_tree(input("Введите дерево поиска: "))
while True:
    print("1. Поиск  2. Добавление  3. Удаление  0. Выход")
    choice = input("Выберите операцию: ")
    if choice == "0":
        break
    if choice not in ("1", "2", "3"):
        print("Неверный пункт меню")
        continue
    value = int(input("Введите значение: "))
    if choice == "1":
        print("Вершина найдена" if contains(root, value) else "Вершина не найдена")
    elif choice == "2":
        root = insert(root, value)
    else:
        root = delete(root, value)

print("Дерево:", format_tree(root))
