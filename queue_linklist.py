class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class QueueLinkedList:
    def __init__(self):
        self.front = self.rear = None

    def enqueue(self, item):
        new_node = Node(item)
        if self.rear is None:
            self.front = self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node

    def dequeue(self):
        if self.front is None:
            return "Queue is empty!"
        temp = self.front
        self.front = temp.next
        if self.front is None:
            self.rear = None
        return temp.data

    def peek(self):
        if self.front is None:
            return "Queue is empty!"
        return self.front.data

    def is_empty(self):
        return self.front is None

    def display(self):
        if self.front is None:
            print("Queue is empty!")
            return
        temp = self.front
        while temp:
            print(temp.data, end=" <- ")
            temp = temp.next
        print("None")


print("Queue using Linked List")
ql = QueueLinkedList()
ql.enqueue(10)
ql.enqueue(20)
ql.enqueue(30)

ql.display()
print("Dequeued:", ql.dequeue())
ql.display()
