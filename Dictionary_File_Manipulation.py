# 1. 任务 (a) [6 marks]：
#    编写一个函数 LoadBooks()，读取 Books.txt 文件中的内容，将其存入一个字典 BookDict 中（BookID 为键，转换为整数类型的 Stock 为值），并返回该字典。如果文件不存在，程序必须捕获异常，输出 "File not found" 并返回一个空字典。
# 2. 任务 (b) [6 marks]：
#    编写一个过程（函数）BorrowBook(BookDict)，接收上述字典作为参数。提示用户输入想要借阅的书籍编号（BookID）：
# 	• 如果该编号存在于字典中，且库存大于 0，则将其库存减 1，并输出 "Book borrowed successfully"。
# 	• 如果该编号存在于字典中，但库存等于 0，则输出 "Out of stock"。
# 	• 如果该编号不存在于字典中，则输出 "Invalid Book ID"。
# 3. 任务 (c) [3 marks]：
#    编写主程序（Main Program），依次调用 LoadBooks() 和 BorrowBook()，最后按照以下格式遍历并输出更新后的所有书籍库存信息：
#    Book ID: B101 | Remaining Stock: 4

# 任务 (a)
def LoadBooks():
    dict = {}
    try:
        # 读取 Books.txt 文件中的内容
        File = open("Books.txt", "r")
        line = File.readline().strip()
        while line != "":
            parts = line.split(",")
            BookID = parts[0]
            Stock = int(parts[1])
            # 将其存入一个字典 BookDict 中
            dict[BookID]= Stock
            line = File.readline().strip()
        # 并返回该字典
        return dict
        File.close()
    # 如果文件不存在，程序必须捕获异常，输出 "File not found"
    except FileNotFoundError:
        print ("File not found")
        # 并返回一个空字典
        return dict

# 任务 (b)
def BorrowBook(BookDict):
    # 提示用户输入想要借阅的书籍编号（BookID)
    BookID = input("Enter borrow book ID: ").strip()
    if BookID in BookDict:
        # 如果该编号存在于字典中，且库存大于 0，则将其库存减 1，并输出 "Book borrowed successfully"
        if BookDict[BookID] > 0:
            BookDict[BookID] -=1
            print("Book borrowed successfully")
        # 如果该编号存在于字典中，但库存等于 0，则输出 "Out of stock"
        elif BookDict[BookID] == 0:
            print("Out of stock")
    # 如果该编号不存在于字典中，则输出 "Invalid Book ID"
    else:
        print("Invalid Book ID")

Library = LoadBooks()
if len(Library) > 0:
    BorrowBook(Library)
    for BookID in Library:
        print(f"Book ID: {BookID} | Remaining Stock: {Library[BookID]}")
else:
    print("There are no books in this library")