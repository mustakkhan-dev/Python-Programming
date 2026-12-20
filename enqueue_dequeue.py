queue = []

# Enqueue operation
queue.append(10)
queue.append(20)
queue.append(30)

print("Queue after enqueue:", queue)

# Dequeue operation
if queue:
    removed = queue.pop(1)
    print("Dequeued element:", removed)

print("Queue after dequeue:", queue)
