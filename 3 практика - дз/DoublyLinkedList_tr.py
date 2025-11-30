from DoublyLinkedList import DoublyLinkedList

dll = DoublyLinkedList ()
dll.insert( -1) # игнорируется
dll.insert(8)
dll.insert(0)
dll.insert(12)
dll.insert( -5) # игнорируется
print("Initial Doubly Linked List :" )
dll.display()
dll.insert(10)
print("After inserting 10: " )
dll.display()
dll.delete(0) # не удаляется
print(" After attempting to delete 0: ")
dll.display()