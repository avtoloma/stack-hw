class Stack:

    def __init__(self):
        self._items = []

    def is_empty(self):
        return len(self._items) == 0

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def size(self):
        return len(self._items)


def check_brackets(brackets_string):
    stack = Stack()
    matching = {')': '(', '}': '{', ']': '['}

    for char in brackets_string:
        if char in matching.values():
            stack.push(char)
        elif char in matching.keys():
            if stack.is_empty() or stack.pop() != matching[char]:
                return "Несбалансированно"

    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"


if __name__ == '__main__':
    test_cases = [
        "(((([{}]))))",
        "[([])((([[[]]])))]{()}",
        "{{[()]}}",
        "}{",
        "{{[(])]}}",
        "[[{())}]"
    ]
    for test in test_cases:
        print(f"{test:30} -> {check_brackets(test)}")