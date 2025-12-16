class PriorityQueue:
    def __init__(self):
        self.queue = []

    def insert(self, element, priority):
        self.queue.append((element, priority))

    def delete(self):
        if not self.queue:
            print("Queue is empty!")
            return

        min_priority_index = 0
        for i in range(len(self.queue)):
            if self.queue[i][1] < self.queue[min_priority_index][1]:
                min_priority_index = i

        element = self.queue.pop(min_priority_index)
        print(f"Deleted element: {element[0]} (priority={element[1]})")

    def display(self):
        if not self.queue:
            print("Queue is empty!")
        else:
            print("Priority Queue:")
            for item in self.queue:
                print(f"{item[0]} (priority={item[1]})")


pq = PriorityQueue()
pq.insert("A", 3)
pq.insert("B", 1)
pq.insert("C", 2)

pq.display()
pq.delete()
pq.display()


