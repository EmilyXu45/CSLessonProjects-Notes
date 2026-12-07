import pickle

# ==========================================
# 1. 定义 student 类
# ==========================================
class TstudentRecord:
    def __init__(self, name="", registerNumber=0, dateOfBirth="", fullTime=False):
        self.name = name
        self.registerNumber = registerNumber
        self.dateOfBirth = dateOfBirth
        self.fullTime = fullTime

# ========================================================
# 2a. 冒泡排序过程：按 registerNumber 升序排列对象数组
# ========================================================
def SortRecordsBubble(StudentArray, Count):
    # 9618 考纲标准带优化的冒泡排序（Bubble Sort）
    Boundary = Count - 1
    NoSwaps = False

    while not NoSwaps:
        NoSwaps = True
        for i in range(Boundary):
            # 比较相邻两个对象的 registerNumber 属性
            if StudentArray[i].registerNumber > StudentArray[i + 1].registerNumber:
                # 关键得分点：交换整个 student 对象，保证姓名/生日/学号同步移动
                Temp = StudentArray[i]
                StudentArray[i] = StudentArray[i + 1]
                StudentArray[i + 1] = Temp
                NoSwaps = False
        Boundary -= 1

# =========================================================
# 2b. 插入排序过程：按 registerNumber 升序排列对象数组
# =========================================================
def SortRecordsInsertion(StudentArray, Count):
    # 9618 考纲标准插入排序（Insertion Sort）
    for i in range(1, Count):
        # 保存当前待插入的完整 student 对象
        ItemToInsert = StudentArray[i]
        CurrentIndex = i - 1

        # 向前查找插入位置，将 registerNumber 大于待插入对象的元素整体右移
        while CurrentIndex >= 0 and StudentArray[CurrentIndex].registerNumber > ItemToInsert.registerNumber:
            StudentArray[CurrentIndex + 1] = StudentArray[CurrentIndex]
            CurrentIndex -= 1

        # 将待插入对象放入空出的正确位置
        StudentArray[CurrentIndex + 1] = ItemToInsert

# ==========================================
# 3. 扩展功能 1：循环录入多条记录存入数组
# ==========================================
MAX_RECORDS = 50
StudentList = [TstudentRecord() for i in range(MAX_RECORDS)]
Count = 0
Finished = False

while not Finished and Count < MAX_RECORDS:
    print(f"\n--- Enter details for student ---")
    NameInput = input("Please enter student name (or press Enter to finish): ").strip()

    if NameInput != "":
    
        StudentList[Count].name = NameInput
        StudentList[Count].registerNumber = int(input("Please enter student's register number: ").strip())
        StudentList[Count].dateOfBirth = input("Please enter student's date of birth (DD/MM/YYYY): ").strip()

        ftInput = input("Please enter True for full-time or False for part-time: ").strip().upper()
        StudentList[Count].fullTime = (ftInput == "TRUE")
      
        Count += 1
    else:
        Finished = True

# ==========================================
# 4. 扩展功能 2：先排序，再批量写入二进制文件
# ==========================================
if Count > 0:
#    SortRecordsBubble(StudentList, Count)
    SortRecordsInsertion(StudentList,Count)

    try:
        studentFile = open('OriginalStudents.dat', 'wb')
        for i in range(Count):
            pickle.dump(StudentList[i], studentFile)
        studentFile.close()
        print(f"\n>>> Successfully sorted and saved {Count} records to OriginalStudents.dat.\n")
    except FileNotFoundError:
        print("Error: Could not write to file.")
else:
    print("\nNo records entered.")

# ==========================================
# 5. 读取并验证二进制文件中的有序记录
# ==========================================
print("=== Reading sorted records from OriginalStudents.dat ===")
try:
    studentFile = open('OriginalStudents.dat', 'rb')
    try:
        while True:
            Record = pickle.load(studentFile)
       
            print(
                f"RegNo: {Record.registerNumber} | "
                f"Name: {Record.name} | "
                f"DOB: {Record.dateOfBirth} | "
                f"FullTime: {Record.fullTime}"
            )
    except EOFError:
        pass
    studentFile.close()
except FileNotFoundError:
    print("Error: File not found.")