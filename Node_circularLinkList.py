class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class CircularLinkList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            new_node.next = self.head
        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = new_node
            new_node.next = self.head

    def traverse(self):
        if not self.head:
            print("The circular linked list is empty")
            return
        temp = self.head
        print("Circular linked list traverse: ", end=" ")
        while True:
            print(temp.data, end=" ")
            temp = temp.next
            if temp == self.head:
                break
        print()

cll = CircularLinkList()
cll.insert(11)
cll.insert(14)
cll.insert(15)
cll.insert(11)
cll.traverse()
