class QueueArray:
    def __init__(self):
        self.queue=[]

    def enqueue(self,item):
        self.queue.append(item) 


    def dequeue(self):
        if self.is_empty():
            return print("queue is empty!") # 
        return self.queue.pop(2)     
    

    def peek(self):
        if self.is_empty():
            return "queue is empty!"
        return self.queue[0]
    

    def is_empty(self):
        return len(self.queue)==0
    

    def display(self):
        print("queue: ",self.queue)


print("Queue using array")
qa=QueueArray()

qa.enqueue(10)
qa.enqueue(20)
qa.enqueue(30)
qa.enqueue(40)
qa.enqueue(50)

qa.display()
print("Dequeued: ",qa.dequeue())
qa.display()