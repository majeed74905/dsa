#priority queue using a min-heap 
import heapq

class MaxHeap:
    def __init__(self):
        self._heap = []

    def insert(self, item):
        heapq.heappush(self._heap, -item)

    def delete(self):
        if len(self._heap) > 0:
            return -heapq.heappop(self._heap)
        else:
            raise Exception("Heap is empty")

    def peek(self):
        if len(self._heap) > 0:
            return -self._heap[0]
        else:
            raise Exception("Heap is empty")

    def size(self):
        return len(self._heap)


class PriorityQueue:
    def __init__(self):
        self.heap = MaxHeap()

    def push(self, item, priority):
        self.heap.insert(priority)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from an empty priority queue")
        return self.heap.delete()

    def is_empty(self):
        return self.heap.size() == 0

# Example usage with user input:
pq = PriorityQueue()

while True:
    print("\nMENU:")
    print("1. Add Task and Priority")
    print("2. Remove Task with Highest Priority")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter the task: ")
        priority = int(input("Enter the priority: "))
        pq.push(task, priority)
        print(f"Task '{task}' with priority {priority} added to the priority queue.")
    elif choice == "2":
        try:
            removed_task = pq.pop()
            print(f"Task '{removed_task}' with highest priority removed from the priority queue.")
        except IndexError:
            print("Priority queue is empty. Cannot remove task.")
    elif choice == "3":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please enter a valid option.")
