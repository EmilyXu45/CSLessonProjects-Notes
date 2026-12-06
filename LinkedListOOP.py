NullPointer = -1
Size = 10

# def __init__(self) ✅
# def InsertBeginning() ✅
# def InsertEnd() ✅
# def InsertNode() ✅
# def FindNode()
# def DeleteNode()
# def OutputLinkedList() ✅
# def OutputReverseLinkedList()

class Node:
    def __init__(self, Data=None, Pointer=NullPointer):
        self.__Data = Data
        self.__Pointer = Pointer

    def getData(self):
        return self.__Data

    def getPointer(self):
        return self.__Pointer

    def setData(self, Data):
        self.__Data = Data

    def setPointer(self, Pointer):
        self.__Pointer = Pointer

class LinkedList:
    def __init__(self):
        self.__StartPointer = -1
        self.__HeapStartPointer = 0
        self.__LinkedList = [Node() for i in range(Size)]

        for i in range(Size -1):
            self.__LinkedList[i].setPointer(i+1)
        self.__LinkedList[Size - 1].setPointer(NullPointer)

    def InsertBeginning(self, Value):
        if self.__HeapStartPointer == NullPointer:
            print("List is full; Cannot add")
            return
        else:
            Temp = self.__StartPointer
            self.__StartPointer = self.__HeapStartPointer
            self.__HeapStartPointer = self.__LinkedList[self.__HeapStartPointer].getPointer()

            self.__LinkedList[self.__StartPointer].setData(Value)
            self.__LinkedList[self.__StartPointer].setPointer(Temp)

    def InsertEnd(self, Value):
        if self.__HeapStartPointer == NullPointer:
            print("List is full; Cannot add")
            return
        else:
            # Create the node to be added
            NewNodePointer = self.__HeapStartPointer
            self.__HeapStartPointer = self.__LinkedList[self.__HeapStartPointer].getPointer()
            self.__LinkedList[NewNodePointer].setData(Value)
            self.__LinkedList[NewNodePointer].setPointer(NullPointer)
            # Check if the list empty; if the list is empty, NewNodePointer must be at the start
            if self.__StartPointer == NullPointer:
                self.__StartPointer = NewNodePointer
            # If list not empty, find the last node, change the pointer of the last node to point to the new node.
            else:
                ThisNodePointer = self.__StartPointer
                while ThisNodePointer != NullPointer:
                    ThisNodePointer = self.__LinkedList[ThisNodePointer].getPointer()
                self.__LinkedList[ThisNodePointer].setPointer(NewNodePointer)

    def InsertNode(self, Value):
        # Check if list is already full
        if self.__HeapStartPointer == NullPointer:
            print("List is full; cannot add more nodes!")
            return
        else:
            # Create the new node to be added
            NewNodePointer = self.__HeapStartPointer
            self.__HeapStartPointer = self.__LinkedList[self.__HeapStartPointer].getPointer()
            self.__LinkedList[NewNodePointer].setData(Value)
            # Cannot set the pointer of the new node yet, because we don't know what thisNodePointer is pointing to

            # Setting PrevNodePointer to NullPointer for escaping the while loop (when list is empty AND when the value to be added is in front of the current data)
            PrevNodePointer = NullPointer
            ThisNodePointer = self.__StartPointer

            while self.__StartPointer != NullPointer and Value > self.__LinkedList[ThisNodePointer].getData():
                PrevNodePointer = ThisNodePointer
                ThisNodePointer = self.__LinkedList[ThisNodePointer].getPointer()

            if PrevNodePointer == NullPointer:
                self.__StartPointer = NewNodePointer
                self.__LinkedList[NewNodePointer].setPointer(ThisNodePointer) # ThisNodePointer = -1 if the list is empty; this is correct as only 1 item has been added so the list finishes
            else:
                self.__LinkedList[PrevNodePointer].setPointer(NewNodePointer)
                self.__LinkedList[NewNodePointer].setPointer(ThisNodePointer)




    def OutputLinkedList(self):
        ThisNodePointer = self.__StartPointer
        while ThisNodePointer != NullPointer:
            print(self.__LinkedList[ThisNodePointer].getData(), end=" ")
            ThisNodePointer = self.__LinkedList[ThisNodePointer].getPointer()
        print()


MyLinkedList = LinkedList()
MyLinkedList.InsertBeginning(10)
MyLinkedList.InsertBeginning(20)
MyLinkedList.InsertBeginning(30)
MyLinkedList.OutputLinkedList()


