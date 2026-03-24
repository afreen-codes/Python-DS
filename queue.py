from collections import deque

# Queue Example (FIFO)
queue = deque()
queue.append("One")
queue.append("Two")
queue.append("Three")
print("Queue:", queue)

print("Removed:", queue.popleft())
print("Queue after remove:", queue)