class Stack:
    def __init__(self):
        self.__items = []

    def push(self, item):
        self.__items.append(item)

    def pop(self):
        return self.__items.pop()

    def peek(self):
        return self.__items[-1]

    def is_empty(self):
        return len(self.__items) == 0

    def size(self):
        return len(self.__items)

    def __str__(self):
        if not self.__items:
            return ""
        return ", ".join(str(item) for item in self.__items)


def is_balanced(brackets):
    """Проверяет сбалансированность скобок"""
    stack = Stack()
    pairs = {")": "(", "]": "[", "}": "{"}

    for char in brackets:
        if char in "([{":
            stack.push(char)
        elif char in ")]}":
            if stack.is_empty() or stack.pop() != pairs[char]:
                return "Несбалансированно"

    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"


if __name__ == "__main__":
    input_brackets = input("Введите скобки: ")
    print(is_balanced(input_brackets))
