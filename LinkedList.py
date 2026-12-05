# '''
# # Traversing linked list
# data = ["ant", "bee", "cat", "dog", "elephant", "ferret", "giraffe"]
# next_node=[4,1,2,6,3,5,-1]
# start = 0
#
# pointer = start #Start with the first item in the data list
# while pointer != -1:
#     print(data[pointer])
#     pointer = next_node[pointer] #Update the pointer to point to the node of the data
#
# # Adding to linked list
# data = ["ant", "bee", "cat", "dog", ""]
# next_node = [2, -1, 3, 1, -1]
# start = 0
# free = 4
#
# # Put eel into the free node.
# data[free] = "eel"
#
# # Make eel point to the old start, then update start.
# next_node[free] = 0
# start = 4
#
# pointer = start
# while pointer != -1:
#     print(data[pointer])
#     pointer = next_node[pointer]
# '''
#
# # Searching through linked list
# data=["ant", "bee", "cat", "dog"]
# next_node = [2, -1, 3, 1]
# start = 0
# target = "dog"
# found = False
#
# pointer = start
# while pointer != -1 and found == False:
#     if data[pointer] == target:
#         found = True
#     else:
#         pointer = next_node[pointer]
#
# print("Found:", found)
# print("Pointer:", pointer)
from hashlib import new

max_size = 10
NullPointer = -1
StartPointer = -1
HeapStartPointer = 0
DataList = [None for i in range(max_size)]
PointerList = [NullPointer for j in range(max_size)]

def initialisation():
    global DataList, PointerList, HeapStartPointer, StartPointer
    for i in range(max_size -1):
        PointerList[i] = i + 1
    PointerList[max_size - 1] = NullPointer

    StartPointer = -1
    HeapStartPointer = 0

def InsertAtBeginning(Value):
    global StartPointer, HeapStartPointer, DataList, PointerList
    if HeapStartPointer == NullPointer:
        print("List is full already")
    else:
        TempPointer = StartPointer
        StartPointer = HeapStartPointer
        HeapStartPointer = PointerList[HeapStartPointer]
        DataList[StartPointer] = Value
        PointerList[StartPointer] = TempPointer

def InsertAtEnd(Value):
    global StartPointer, HeapStartPointer, DataList, PointerList
    if HeapStartPointer == NullPointer:
        print("List is full already")
    else:
        NewNodePointer = HeapStartPointer
        HeapStartPointer = PointerList[HeapStartPointer]
        DataList[NewNodePointer] = Value
        PointerList[NewNodePointer] = NullPointer

        if StartPointer == NullPointer:
            StartPointer = NewNodePointer
        else:
            ThisNodePointer = StartPointer
            while PointerList[ThisNodePointer] != NullPointer:
                ThisNodePointer = PointerList[ThisNodePointer]
            PointerList[ThisNodePointer] = NewNodePointer

def InsertNode(Value):
    global StartPointer, HeapStartPointer, DataList, PointerList
    if HeapStartPointer == NullPointer:
        print("List is full; Cannot add")
        return
    else:
        NewNodePointer = HeapStartPointer
        HeapStartPointer = PointerList[HeapStartPointer]
        DataList[NewNodePointer] = Value

        PrevNodePointer = NullPointer
        ThisNodePointer = StartPointer

        #Value > DataList[ThisNodePointer] because we are inserting Value in front; if Value is bigger then we have to traverse to the next node
        while ThisNodePointer != NullPointer and Value > DataList[ThisNodePointer]:
            PrevNodePointer = ThisNodePointer
            ThisNodePointer = PointerList[ThisNodePointer]

        if PrevNodePointer == NullPointer:
            StartPointer = NewNodePointer
            PointerList[NewNodePointer] = ThisNodePointer
        else:
            PointerList[PrevNodePointer] = NewNodePointer
            PointerList[NewNodePointer]= ThisNodePointer


def FindNode(Data):
    global StartPointer, HeapStartPointer, DataList, PointerList
    ThisNodePointer = StartPointer
    while ThisNodePointer != NullPointer:
        if DataList[ThisNodePointer] == Data:
            return ThisNodePointer
        else:
            ThisNodePointer = PointerList[ThisNodePointer]
    return NullPointer

def DeleteNode(Value):
    global StartPointer, HeapStartPointer, DataList, PointerList
    #Check if list is empty
    if StartPointer == NullPointer:
        print("List is empty; Cannot delete node")
    else:
        ThisNodePointer = StartPointer
        #while the final node has not been reached (ThisNodePointer would be -1 either at the start or end) AND node with value has not been found.
        while ThisNodePointer != NullPointer and DataList[ThisNodePointer] != Value:
            #Store the pointer of the node before the one to be deleted
            PrevNodePointer = ThisNodePointer
            #Pointer moves to the next node to search
            ThisNodePointer = PointerList[ThisNodePointer]
        #The end of list is reached
        if ThisNodePointer == NullPointer:
            print(f"Node with value {Value} is not found")
        else:
            if ThisNodePointer == StartPointer:
                DataList[ThisNodePointer] = None
                StartPointer = PointerList[ThisNodePointer]
            else:
                DataList[ThisNodePointer] = None
                PointerList[PrevNodePointer] = PointerList[ThisNodePointer]

            PointerList[ThisNodePointer] = HeapStartPointer
            HeapStartPointer = ThisNodePointer

def OutputLinkedList():
    global StartPointer, ThisNodePointer, DataList, PointerList
    ThisNodePointer = StartPointer
    if ThisNodePointer != NullPointer:
        while ThisNodePointer != NullPointer:
            print(f"{DataList[ThisNodePointer]}")
            ThisNodePointer = PointerList[ThisNodePointer]
    else:
        print(f"List is empty")

def ReverseLinkedList(CurrentPointer):
    global StartPointer, ThisNodePointer, DataList, PointerList

    if CurrentPointer == NullPointer:
        return
    else:
        ReverseLinkedList(PointerList[CurrentPointer])
        print(f"{DataList[CurrentPointer]}")


# initialisation()
# print(DataList)
# print(PointerList)
# InsertAtBeginning(10)
# InsertAtBeginning(20)
# InsertAtBeginning(30)
# print(DataList)
# print(PointerList)
# print(StartPointer)
# print(HeapStartPointer)
#
# InsertAtEnd(50)
# InsertAtEnd(60)
# InsertAtEnd(70)
# print(DataList)
# print(PointerList)
# print(StartPointer)
# print(HeapStartPointer)
#
# InsertAtBeginning(80)
# InsertAtBeginning(90)
# InsertAtEnd(100)
# InsertAtEnd(110)
# InsertAtEnd(120)
# print(DataList)
# print(PointerList)
# print(StartPointer)
# print(HeapStartPointer)
#
# Value = FindNode(60)
# print(Value)
# Value = FindNode(40)
# print(Value)

# initialisation()
# InsertAtBeginning(10)
# InsertAtBeginning(30)
# InsertAtBeginning(20)
# DeleteNode(30)
# print(DataList)
# print(PointerList)
# print(f"List Start Pointer: {StartPointer}")
# print(f"Heap Start Pointer: {HeapStartPointer}")

# initialisation()
# InsertNode(10)
# InsertNode(20)
# InsertNode(5)
# InsertNode(30)
# print(DataList)
# print(PointerList)
# print(f"List Start Pointer: {StartPointer}")
# print(f"Heap Start Pointer: {HeapStartPointer}")
# print(f"Linked List:")
# OutputLinkedList()
# print()
# # Must use StartPointer because after all linked-list manipulations, the start position have changed. So to start from the very start of the linked list, we must use the StartPointer
# print(f"Reversed List:")
# ReverseLinkedList(StartPointer)