class Queue:

    def __init__(self, max_size=10):
        #PRIVATE self.__Queue: ARRAY[0,10] OF ANY
        #PRIVATE self.__FrontPointer: INTEGER
        #PRIVATE self.__RearPointer: INTEGER
        #PRIVATE self.__QueueLength: INTEGER
        #PRIVATE self.__QueueFull: INTEGER
        self.__Queue = [None for i in range(max_size)]
        self.__FrontPointer = 0
        self.__RearPointer = -1
        self.__QueueLength = 0
        self.__QueueFull = max_size

    def enqueue(self, item):
        if self.__QueueLength < self.__QueueFull:
            self.__RearPointer = (self.__RearPointer + 1)% self.__QueueFull
            self.__Queue[self.__RearPointer] = item
            self.__QueueLength += 1
        else:
            print("Queue is full; cannot enqueue")

    def dequeue(self):
        if self.__QueueLength == 0:
            print("Cannot dequeue")
            return None
        else:
            value = self.__Queue[self.__FrontPointer]
            self.__Queue[self.__FrontPointer] = None
            self.__FrontPointer = (self.__FrontPointer + 1)% self.__QueueFull
            self.__QueueLength -= 1
            return value

    def peek(self):
        print(f"Queue: {self.__Queue}")
        print(f"Front Pointer: {self.__FrontPointer}, RearPointer: {self.__RearPointer}, QueueLength: {self.__QueueLength}")


MyQueue = Queue(5)
MyQueue.enqueue(10)
MyQueue.enqueue(20)
MyQueue.enqueue(30)
MyQueue.enqueue(40)
MyQueue.enqueue(50)
MyQueue.peek()
MyQueue.enqueue(60)

dequeueValue = MyQueue.dequeue()
print(dequeueValue)
dequeueValue = MyQueue.dequeue()
print(dequeueValue)
dequeueValue = MyQueue.dequeue()
print(dequeueValue)
MyQueue.peek()
MyQueue.enqueue(50)
MyQueue.enqueue(60)

MyQueue.peek()