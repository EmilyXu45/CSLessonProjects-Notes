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

# 任务 (a): 读取文件存入字典 + 异常处理
def LoadBooks():
    book_dict = {}
    try:
        # 使用 'r' 模式打开文件
        file = open("Books.txt", "r")
        for line in file:
            # 1. 去除行尾的换行符 \n
            clean_line = line.strip()
            # 2. 按逗号分割成列表，例如 ['B101', '5']
            if clean_line != "":  # 防止文件末尾有空行导致报错
                parts = clean_line.split(",")
                book_id = parts[0]
                stock = int(parts[1])  # 必须转换为整数！
                # 3. 存入字典
                book_dict[book_id] = stock
        file.close()
    except FileNotFoundError:  # 9618 考纲也接受 except IOError: 或 except:
        print("File not found")
    
    return book_dict

# 任务 (b): 查找字典并更新库存
def BorrowBook(book_dict):
    target_id = input("Enter Book ID to borrow: ").strip()
    
    # 检查 Key 是否存在
    if target_id in book_dict:
        if book_dict[target_id] > 0:
            book_dict[target_id] = book_dict[target_id] - 1
            print("Book borrowed successfully")
        else:
            print("Out of stock")
    else:
        print("Invalid Book ID")

# 任务 (c): 主程序调用与格式化输出
# 1. 加载数据
library_inventory = LoadBooks()

# 2. 执行借书操作（仅当字典不为空时执行）
if len(library_inventory) > 0:
    BorrowBook(library_inventory)

    # 3. 按要求格式遍历输出字典内容
    print("\n--- Updated Inventory ---")
    for book_id in library_inventory:
        print(f"Book ID: {book_id} | Remaining Stock: {library_inventory[book_id]}")