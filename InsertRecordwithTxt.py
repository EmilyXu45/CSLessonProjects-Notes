class Student():
    def __init__(self, StudentID, StudentName, StudentScore):
        self.__StudentID = StudentID
        self.__StudentName = StudentName
        self.__StudentScore = StudentScore

    def GetStudentID(self):
        return self.__StudentID
    def GetStudentName(self):
        return self.__StudentName
    def GetStudentScore(self):
        return self.__StudentScore

def InsertStudent():
    ID = int(input("Enter student ID: "))
    Name = input("Enter student name: ")
    Score = int(input("Enter student score: "))
    NewStudentRecord = f"{ID}, {Name}, {Score}\n"
    NewStudent = Student(ID, Name, Score)

    recordAddedFlag = False
    studentFile = open("studentFile.txt", "r")
    NewStudentFile = open("newStudentFile.txt", "w")

    try:
        line = studentFile.readline()
        while line != "" and not recordAddedFlag:
            parts = line.split(",")
            CurrentStudentID = parts[0]

            if NewStudent.GetStudentID() > int(CurrentStudentID):
                NewStudentFile.write(line.strip() + "\n")
            else:
                NewStudentFile.write(NewStudentRecord)
                NewStudentFile.write(line.strip() + "\n")
                recordAddedFlag = True

            line = studentFile.readline()

        if not recordAddedFlag:
            NewStudentFile.write(NewStudentRecord)
        else:
            while line != "":
                NewStudentFile.write(line.strip() + "\n")
                line = studentFile.readline()

    except FileNotFoundError:
        print("File not found")

    studentFile.close()
    NewStudentFile.close()

while True:
    reply = input("Continue program Y/N: ")
    if reply == "Y":
        InsertStudent()
    else:
        break



