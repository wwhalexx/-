class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Stack:
    def __init__(self, push_limit_per_call=1):
        self.__push_limit_per_call = push_limit_per_call
        self.__top = None
        self.__size = 0

    def push(self, *args):
        count = 0
        for value in args:
            if count >= self.__push_limit_per_call:
                break
            new_node = Node(value)
            new_node.next = self.__top
            self.__top = new_node
            self.__size += 1
            count += 1
        return count

    def pop(self):
        if self.is_empty():
            return None
        value = self.__top.value
        self.__top = self.__top.next
        self.__size -= 1
        return value

    def is_empty(self):
        return self.__top is None

    def size(self):
        return self.__size

    def peek(self):
        if self.is_empty():
            return None
        return self.__top.value