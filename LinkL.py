class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.tail is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

    def delete_from_beginning(self):
        if self.head is None:
            print("List is empty, cannot delete")
            return
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None

    def delete_from_end(self):
        if self.tail is None:
            print("List is empty, cannot delete")
            return
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None

    def display_forward(self):
        current = self.head
        print("List (forward):", end=" ")
        while current:
            print(current.data, end=" <-> ")
            current = current.next
        print("None")

    def display_backward(self):
        current = self.tail
        print("List (backward):", end=" ")
        while current:
            print(current.data, end=" <-> ")
            current = current.prev
        print("None")


# Example usage:
dll = DoublyLinkedList()
dll.insert_at_beginning(100)
dll.insert_at_end(200)
dll.insert_at_end(300)
dll.display_forward()    
dll.display_backward()   
dll.delete_from_beginning()
dll.display_forward()    
dll.delete_from_end()
dll.display_forward()    
