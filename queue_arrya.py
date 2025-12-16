class QueueArray:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if self.is_empty():
            return "Queue is empty!"
        return self.queue.pop(0)

    def peek(self):
        if self.is_empty():
            return "Queue is empty!"
        return self.queue[0]

    def is_empty(self):
        return len(self.queue) == 0

    def display(self):
        print("Queue:", self.queue)


print("Queue using Array")
qa = QueueArray()
qa.enqueue(10)
qa.enqueue(20)
qa.enqueue(30)
qa.display()
print("Dequeued:", qa.dequeue())
