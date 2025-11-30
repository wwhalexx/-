class BinElement:
    def __init__(self, bin_val):
        self.key_value = bin_val
        self.left_node = None
        self.right_node = None

    def __str__(self):
        return f'{self.key_value}'

class IndexTree:
    def __init__(self):
        self.first_element = None

    def insert_key(self, value):
        if self.first_element is None:
            self.first_element = BinElement(value)
            return self.first_element
        else:
            return self._insert_key_helper(self.first_element, value)
        
    def _insert_key_helper(self, current_node: BinElement, value):
        if value < current_node.key_value:
            if current_node.left_node is None:
                current_node.left_node = BinElement(value)
                return current_node.left_node
            return self._insert_key_helper(current_node.left_node, value)
        else:
            if current_node.right_node is None:
                current_node.right_node = BinElement(value)
                return current_node.right_node
            return self._insert_key_helper(current_node.right_node, value)

    def search_key(self, value):
        if self.first_element is None:
            return None
        return self._search_key_helper(self.first_element, value)

    def _search_key_helper(self, current_node, value):
        if current_node is None:
            return None
        if current_node.key_value == value:
            return current_node
        if value < current_node.key_value:
            return self._search_key_helper(current_node.left_node, value)
        else:
            return self._search_key_helper(current_node.right_node, value)
