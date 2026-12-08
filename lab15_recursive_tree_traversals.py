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


def preorder(node, values):
    if node:
        values.append(node.value)
        preorder(node.left, values)
        preorder(node.right, values)


def inorder(node, values):
    if node:
        inorder(node.left, values)
        values.append(node.value)
        inorder(node.right, values)


def postorder(node, values):
    if node:
        postorder(node.left, values)
        postorder(node.right, values)
        values.append(node.value)


root = parse_tree(input("Введите дерево: "))
for name, traversal in (("Прямой обход", preorder), ("Центральный обход", inorder), ("Концевой обход", postorder)):
    values = []
    traversal(root, values)
    print(name + ":", *values)
