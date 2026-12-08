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


root = parse_tree(input("Введите дерево: "))
stack = [root] if root else []
values = []
while stack:
    node = stack.pop()
    values.append(node.value)
    if node.right:
        stack.append(node.right)
    if node.left:
        stack.append(node.left)
print("Прямой обход:", *values)
