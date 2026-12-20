class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    # Push operation
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node

    # Pop operation
    def pop(self):
        if self.top is None:
            print("Stack is empty")
        else:
            print("Popped element:", self.top.data)
            self.top = self.top.next

    # Display stack
    def display(self):
        temp = self.top
        print("Stack elements:")
        while temp:
            print(temp.data)
            temp = temp.next


stack = Stack()

stack.push(10)
stack.push(20)
stack.push(30)

stack.display()

stack.pop()

print("After popping:")
stack.display()
