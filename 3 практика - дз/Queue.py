class Queue:

    def __init__(self, enqueue_pairs=False):
        self._tube = []
        self._enqueue_pairs = enqueue_pairs

    def enqueue(self, *args):
        if len(args) == 2:
            self._tube.append((args[0], args[1]))
        else:
            if len(args) == 1:
                self._tube.append(args[0])
                return True
            return None
        
    def dequeue(self):
        if self.is_empty():
            return None
        return self._tube.pop(0)
    
    def is_empty(self):
        return len(self._tube) == 0
    

