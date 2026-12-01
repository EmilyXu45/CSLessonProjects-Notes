stack = [None for i in range (10)]
TopPointer = -1
BasePointer = 0
StackFull = 3

def push(item):
    global TopPointer, stack
    if TopPointer < StackFull -1:
        TopPointer +=1
        stack[TopPointer] = item
    else:
        print("Stack is full")

def pop():
    global TopPointer, BasePointer, stack
    if TopPointer < BasePointer:
        print("Stack is empty; cannot pop")
        return None
    else:
        value = stack[TopPointer]
        stack[TopPointer] = None
        TopPointer -=1
        return value

def peek():
    global TopPointer, stack
    return stack[TopPointer]

push(10)
push(20)
push(30)
print(stack[TopPointer])
push(40)

pop_value = pop()
print(pop_value)
pop_value = pop()
print(pop_value)
pop_value = pop()
print(pop_value)
pop_value = pop()
print(pop_value)
push(50)
push(60)
print(stack[TopPointer])