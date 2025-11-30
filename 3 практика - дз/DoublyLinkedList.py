class Node:
    def __init__(self, content):
        self._stored_value = content
        self._connection_next = None
        self._connection_prev = None


class DoublyLinkedList:
    def __init__(self):
        self._input = None  
        self._output = None 

    def display(self):
        values = []
        current = self._input
        while current:
            values.append(str(current._stored_value))
            current = current._connection_next
        print(f"List: [{' '.join(values)}] (размер: {len(values)})")

    def insert(self, value):
        if value < 0:
            return 

        new_node = Node(value)

        if self._input is None:  
            self._input = self._output = new_node
        else:  
            self._output._connection_next = new_node
            new_node._connection_prev = self._output
            self._output = new_node

    def delete(self, value):
        if value <= 0:
            return  

        current = self._input
        while current:
            if current._stored_value == value:
                if current == self._input:
                    self._input = current._connection_next
                    if self._input:
                        self._input._connection_prev = None
                elif current == self._output:
                    self._output = current._connection_prev
                    if self._output:
                        self._output._connection_next = None
                else:
                    current._connection_prev._connection_next = current._connection_next
                    current._connection_next._connection_prev = current._connection_prev
                return  
            current = current._connection_next


