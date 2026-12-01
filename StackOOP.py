class Stack:

    def __init__(self, max_size = 10):

        #PRIVATE __Stack: ARRAY[0:10] OF ANY
        #PRIVATE __TopPointer: INTEGER
        #PRIVATE __BasePointer: INTEGER
        #PRIVATE __StackFull: INTEGER

        self.__Stack = [None for i in range(max_size)]
        self.__TopPointer = -1
        self.__BasePointer = 0
        self.__StackFull = max_size

    def push(self, item):
        if self.__TopPointer < self.__StackFull - 1:
            self.__TopPointer += 1
            self.__Stack[self.__TopPointer] = item
        else:
            print("Stack is full")

    def pop(self):
        if self.__TopPointer < self.__BasePointer:
            print("Stack is empty")
            return None
        else:
            value = self.__Stack[self.__TopPointer]
            self.__Stack[self.__TopPointer] = None
            self.__TopPointer -= 1
            return value

    def peek(self):
        if self.__TopPointer == self.__BasePointer:
            print("Stack is empty")
            return None
        else:
            return self.__Stack[self.__TopPointer]

MyStack = Stack(3)
MyStack.push(10)
MyStack.push(20)
MyStack.push(30)
print(MyStack.peek())
MyStack.push(40)

popped_value = MyStack.pop()
print(popped_value)
popped_value = MyStack.pop()
print(popped_value)
popped_value = MyStack.pop()
print(popped_value)
MyStack.push(50)
MyStack.push(60)
print(MyStack.peek())