import pickle
import os

# 1. 对应伪代码的 TYPE TstudentRecord（用类模拟记录结构）
class TstudentRecord:
    def __init__(self, name="", registerNumber=0, dateOfBirth="", fullTime=False):
        self.name = name
        self.registerNumber = registerNumber
        self.dateOfBirth = dateOfBirth
        self.fullTime = fullTime

# 2. 初始化变量与文件名
recordAddedFlag = False
studentFile = "OriginalStudents.dat"
newStudentFile = "newStudentFile.dat"

# 3. 获取新学生信息
newStudentRecord = TstudentRecord()
print("Please enter student details")
newStudentRecord.name = input("Please enter student name: ")
newStudentRecord.registerNumber = int(input("Please enter student's register number: "))
newStudentRecord.dateOfBirth = input("Please enter student's date of birth(DD/MM/YYYY): ")
fullTimeInput = input("Please enter True for full-time or False for part-time: ")
newStudentRecord.fullTime = (fullTimeInput.strip().upper() == "TRUE")

# 4. 打开文件并按顺序插入记录（"wb" 和 "rb" 对应二进制读写模式）
with open(newStudentFile, "wb") as outFile:
    # 加上 try-except 防止原文件不存在或读取到文件末尾报错（9618 Paper 4 核心考点）
    try:
        with open(studentFile, "rb") as inFile:
            while not recordAddedFlag:
                try:
                    studentRecord = pickle.load(inFile)  # 对应 GETRECORD
                    if newStudentRecord.registerNumber > studentRecord.registerNumber:
                        pickle.dump(studentRecord, outFile)  # 对应 PUTRECORD
                    else:
                        pickle.dump(newStudentRecord, outFile)
                        pickle.dump(studentRecord, outFile)
                        recordAddedFlag = True
                except EOFError:  # 对应伪代码的 EOF(studentFile)
                    break

            # 5. 收尾逻辑：处理新记录最大（放最后）或拷贝剩余旧记录
            if not recordAddedFlag:
                pickle.dump(newStudentRecord, outFile)
            else:
                while True:
                    try:
                        studentRecord = pickle.load(inFile)
                        pickle.dump(studentRecord, outFile)
                    except EOFError:
                        break
    except FileNotFoundError:
        # 如果原文件尚不存在，直接写入第一条新记录
        pickle.dump(newStudentRecord, outFile)

# 5. 删除旧文件并将新文件重命名为原文件名
if os.path.exists(studentFile):
    os.remove(studentFile)
os.rename(newStudentFile, studentFile)

# ==========================================
# 6. 读取并验证二进制文件中的有序记录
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