import pickle

# ==========================================
# 1. 定义记录类（对应伪代码 TYPE TstudentRecord）
# ==========================================
class TstudentRecord:
    def __init__(self, name="", registerNumber=0, dateOfBirth="", fullTime=False):
        self.name = name                        # STRING
        self.registerNumber = registerNumber    # INTEGER
        self.dateOfBirth = dateOfBirth          # DATE (存为 "DD/MM/YYYY" 字符串)
        self.fullTime = fullTime                # BOOLEAN

# ==========================================
# 2. 初始化固定长度记录数组与控制变量
# ==========================================
# 模拟伪代码 DECLARE studentRecord : ARRAY[1:50] OF TstudentRecord
# Python 下标从 0 到 49，共 50 个元素
studentRecord = [TstudentRecord() for i in range(50)]
studentFile = "studentFile.dat"
counter = 0
Finished = False

# ==========================================
# 3. 写入阶段：交互式录入并序列化存入二进制文件
# ==========================================
try:
    # 必须使用 "wb" (Write Binary) 模式配合 pickle.dump
    File = open(studentFile, "wb")

    # Python 没有 REPEAT...UNTIL，用 while True + 底部条件判断等价模拟
    while True:
        print("\nPlease enter student details")
        inputName = input("Please enter student name (or press Enter to finish): ").strip()

        if inputName != "":
            studentRecord[counter].name = inputName

            # 考纲防错：确保学号输入为整数
            studentRecord[counter].registerNumber = int(input("Please enter student's register number: ").strip())
            studentRecord[counter].dateOfBirth = input("Please enter student's date of birth (DD/MM/YYYY): ").strip()

            # 将用户输入的 "TRUE" / "FALSE" 转换为 Python 布尔值
            ftInput = input("Please enter TRUE for full-time or FALSE for part-time: ").strip().upper()
            studentRecord[counter].fullTime = (ftInput == "TRUE")

            # 对应伪代码 PUTRECORD：将整个对象序列化写入二进制文件
            pickle.dump(studentRecord[counter], File)
            counter += 1
        else:
            Finished = True

        # 对应伪代码 UNTIL (Finished = TRUE) OR (counter > 50)
        if Finished or counter >= 50:
            break

    File.close()
    print(f"\n>>> 成功写入 {counter} 条记录至 {studentFile}。\n")

except FileNotFoundError:
    print("Error: Could not open file for writing.")

# ==========================================

print("The file contains these records:")
try:
    # 必须使用 "rb" (Read Binary) 模式配合 pickle.load
    File = open(studentFile, "rb")
    counter = 0

    # 内层 try...except 捕获 EOFError（即使文件为空也能安全退出，绝不崩溃）
    try:
        while counter < 50:
            # 对应伪代码 GETRECORD：还原出完整的 TstudentRecord 对象
            studentRecord[counter] = pickle.load(File)

            print(
                f"{studentRecord[counter].name} | "
                f"{studentRecord[counter].registerNumber} | "
                f"{studentRecord[counter].dateOfBirth} | "
                f"{studentRecord[counter].fullTime}"
            )
            counter += 1
    except EOFError:
        # 到达文件末尾（或文件本身为空）时自动跳转至此，正常结束读取
        pass

    File.close()

except FileNotFoundError:
    print("Error: Could not open file for reading.")