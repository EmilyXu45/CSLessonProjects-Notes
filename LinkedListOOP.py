from LinkedList import ReverseLinkedList

NullPointer = -1
Size = 10

# def __init__(self) ✅
# def InsertBeginning() ✅
# def InsertEnd() ✅
# def InsertNode() ✅
# def FindNode() ✅
# def DeleteNode() ✅
# def OutputLinkedList() ✅
# def OutputReverseLinkedList() ✅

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
                while self.__LinkedList[ThisNodePointer].getPointer() != NullPointer:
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

            while ThisNodePointer != NullPointer and Value > self.__LinkedList[ThisNodePointer].getData():
                PrevNodePointer = ThisNodePointer
                ThisNodePointer = self.__LinkedList[ThisNodePointer].getPointer()

            if PrevNodePointer == NullPointer:
                self.__StartPointer = NewNodePointer
                self.__LinkedList[NewNodePointer].setPointer(ThisNodePointer) # ThisNodePointer = -1 if the list is empty; this is correct as only 1 item has been added so the list finishes
            else:
                self.__LinkedList[PrevNodePointer].setPointer(NewNodePointer)
                self.__LinkedList[NewNodePointer].setPointer(ThisNodePointer)

    def FindNode(self, Value):
            ThisNodePointer = self.__StartPointer
            while ThisNodePointer != NullPointer:
                if self.__LinkedList[ThisNodePointer].getData() == Value:
                    return ThisNodePointer
                else:
                    ThisNodePointer = self.__LinkedList[ThisNodePointer].getPointer()
            return NullPointer

    def DeleteNode(self, Value):
        # Check if list contain any nodes
        if self.__StartPointer == NullPointer:
            print("List is empty, cannot delete")
            return
        else:
            ThisNodePointer = self.__StartPointer
            # while it is NOT the end of the list and the to-be deleted node is not found yet
            while ThisNodePointer != NullPointer and self.__LinkedList[ThisNodePointer].getData() != Value:
                PrevNodePointer = ThisNodePointer
                ThisNodePointer = self.__LinkedList[ThisNodePointer].getPointer()
            # Reached the end of the list
            if ThisNodePointer == NullPointer:
                print(f"Node with value {Value} has not been found")
            else:
                # Found at the start of the list
                if ThisNodePointer == self.__StartPointer:
                    self.__LinkedList[ThisNodePointer].setData(None)
                    self.__StartPointer = self.__LinkedList[ThisNodePointer].getPointer()
                else:
                    self.__LinkedList[ThisNodePointer].setData(None)
                    self.__LinkedList[PrevNodePointer].setPointer(self.__LinkedList[ThisNodePointer].getPointer())

                # Move the deleted node into heap & change the start position of heap
                self.__LinkedList[ThisNodePointer].setPointer(self.__HeapStartPointer)
                self.__HeapStartPointer = ThisNodePointer

    def OutputLinkedList(self):
        ThisNodePointer = self.__StartPointer
        while ThisNodePointer != NullPointer:
            print(self.__LinkedList[ThisNodePointer].getData(), end=" ")
            ThisNodePointer = self.__LinkedList[ThisNodePointer].getPointer()
        print()

    def __ReverseLinkedList(self, CurrentPosition):
        if CurrentPosition == NullPointer:
            return
        else:
            self.__ReverseLinkedList(self.__LinkedList[CurrentPosition].getPointer())
            print(self.__LinkedList[CurrentPosition].getData(), end=" ")

    def ReversedLinkedList(self):
        self.__ReverseLinkedList(self.__StartPointer)
        print()


# MyLinkedList = LinkedList()
#
# MyLinkedList.InsertEnd(50)
# MyLinkedList.InsertEnd(60)
# MyLinkedList.InsertEnd(70)
# MyLinkedList.InsertEnd(80)
# MyLinkedList.InsertBeginning(20)
# MyLinkedList.InsertBeginning(10)
# MyLinkedList.InsertNode(30)
# MyLinkedList.InsertNode(40)
# MyLinkedList.InsertNode(90)
# MyLinkedList.InsertBeginning(5)
# MyLinkedList.InsertNode(300)
# MyLinkedList.DeleteNode(50)
# MyLinkedList.InsertNode(300)
# MyLinkedList.DeleteNode(5)
# MyLinkedList.DeleteNode(10)
# MyLinkedList.DeleteNode(20)
# MyLinkedList.InsertBeginning(20)
# MyLinkedList.InsertBeginning(10)
# MyLinkedList.InsertEnd(100)
# MyLinkedList.DeleteNode(300)
# MyLinkedList.InsertNode(50)
# MyLinkedList.DeleteNode(10)
# MyLinkedList.DeleteNode(100)
#
# MyLinkedList.OutputLinkedList()
# print(MyLinkedList.FindNode(80))
# print(MyLinkedList.FindNode(50))
# MyLinkedList.ReversedLinkedList()
#

