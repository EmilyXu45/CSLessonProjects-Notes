import os

class Student():
    def __init__(self, StudentID=0, StudentName="", StudentScore=0):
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
    NewStudentRecord = (f"{ID}, {Name}, {Score} \n")
    NewStudent = Student(ID, Name, Score)


    NewStudentFile = open("NewStudentFile.txt", "w")
    recordAddedFlag = False

    try:
        with open("studentFile.txt", "r") as studentFile:
            line = studentFile.readline()
            while line != "" and not recordAddedFlag:
                parts = line.split(",")
                CurrentStudentID = parts[0]

                if NewStudent.GetStudentID() > int(CurrentStudentID):
                    NewStudentFile.write(line)
                else:
                    NewStudentFile.write(NewStudentRecord)
                    NewStudentFile.write(line)
                    recordAddedFlag = True

                line = studentFile.readline()

            if not recordAddedFlag:
                NewStudentFile.write(NewStudentRecord)
            else:
                while line != "":
                    NewStudentFile.write(line)
                    line = studentFile.readline()

    except FileNotFoundError:
        print("File not found")
        NewStudentFile.write(NewStudentRecord)

    NewStudentFile.close()

    if os.path.exists("studentFile.txt"):
        os.remove("studentFile.txt")
    os.rename("NewStudentFile.txt", "studentFile.txt")

while True:
    reply = input("Continue program Y/N: ")
    if reply == "Y":
        InsertStudent()
    else:
        break



