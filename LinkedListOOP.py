NullPointer = -1
Size = 10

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
            print("List is full; cannot add")
            return
        else:
            Temp = self.__StartPointer
            self.__StartPointer = self.__HeapStartPointer
            self.__HeapStartPointer = self.__LinkedList[self.__HeapStartPointer].getPointer()

            self.__LinkedList[self.__StartPointer].setData(Value)
            self.__LinkedList[self.__StartPointer].setPointer(Temp)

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


