Mylist = [9,8,7,6,5,4,3,2,1]

Count = len(Mylist)

# for index in range (1, Count):
#     ComparisonValue = Mylist[index]
#     CurrentIndex = index -1
#     while CurrentIndex >= 0 and Mylist[CurrentIndex]>ComparisonValue:
#         Mylist[CurrentIndex+1] = Mylist[CurrentIndex]
#         CurrentIndex = CurrentIndex - 1
#
#     Mylist[CurrentIndex + 1]= ComparisonValue
# print(Mylist)

Boundary = len(Mylist) -1
NoSwap = False
while NoSwap == False:
    NoSwap = True
    for i in range (Boundary):
        if Mylist[i] > Mylist[i+1]:
            temp = Mylist[i]
            Mylist[i] = Mylist[i+1]
            Mylist[i+1] = temp
            NoSwap = False
    Boundary -= 1

print(Mylist)