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
            print(f"Enqueued: {item}")
            return
        self.rear.next = new_node
        self.rear = new_node
        print(f"Enqueued: {item}")

    def dequeue(self):
        if self.front is None:
            print("Queue is empty!")
            return None
        temp = self.front
        self.front = temp.next
        if self.front is None:
            self.rear = None
        print(f"Dequeued: {temp.data}")
        return temp.data

    def peek(self):
        if self.front is None:
            print("Queue is empty!")
            return None
        print(f"Front element: {self.front.data}")
        return self.front.data

    def is_empty(self):
        return self.front is None

    def display(self):
        if self.front is None:
            print("Queue is empty!")
            return
        temp = self.front
        print("Queue elements: ", end="")
        while temp:
            print(temp.data, end=" <- " if temp.next else "")
            temp = temp.next
        print()

# Example usage
q = QueueLinkedList()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)
q.enqueue(50)

q.display()
q.dequeue()
q.display()
q.peek()
q.display()
