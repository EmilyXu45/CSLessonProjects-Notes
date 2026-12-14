# # Question 1
#
# # part (a)
#
# def IterativeBinary(Value):
#     Result = ""
#     while Value > 0:
#         Result = str(Value%2) + Result
#         Value = Value //2
#     return Result
#
# # part (b)
#
# def RecursiveBinary(Value):
#     if Value < 2:
#         return str(Value)
#     else:
#         return RecursiveBinary(Value //2) + str(Value%2)
#
# # part (c)
#
# Number = int(input("Enter a positive integer: "))
# IterativeValue = IterativeBinary(Number)
# RecursiveValue = RecursiveBinary(Number)
# print(f"{IterativeValue} {RecursiveValue}")
#
# # part (d) Testing with values
# # 5: 101 101
# # 13: 1101 1101
# # 32: 100000 100000

# Question 2:

# part (a)

class Note:
    # Constructor
    def __init__(self, code, duration):
        self.code = code
        self.duration = duration

    def get_duration_ms(self, rate):
        return self.duration * rate

# part (b)

class Lyric:

    def __init__(self, text):
        self.text = text

    def __str__(self):
        return self.text

# part (c)

class SongStep:

    def __init__(self, note, lyrics):
        self.Note = note
        self.Lyrics = lyrics

    def display(self):
        print(f"{self.Note} {self.Lyrics}")

# part (d)

class Song:

    def __init__(self, title):
        self.title = title
        self.notes = []
        self.lyrics = []
        self.steps = []

    def load_notes(self, filename):
        with open (filename, "r") as notes:
            for line in notes:
                parts = line.strip().split(",")
                code = parts[0]
                duration = parts[1]
                self.notes.append(Note(code, duration))

    def load_lyrics(self, filename):
        with open (filename, "r") as lyrics:
            for line in lyrics:
                text = line.strip()
                self.lyrics.append(Lyric(text))

    def build_steps(self):
        for i in len(self.lyrics):
            self.steps.append(SongStep(self.notes[i], self.lyrics[i]))

    # part (f)

    def total_duration(self, rate):
        for i in len(self.notes):
            totalDuration = self.notes[i].get_duration_ms(rate) + totalDuration
        totalDurationSec = totalDuration / 1000
        return totalDurationSec

    # part (g)

    def display_section(self,start, end):
        for i in (start, end):
            line = self.steps[i].display(self)
            print (line)


# part (e)

song = Song("Golden (Easy Version)")
song.load_notes("notes.txt")
song.load_lyrics("lyrics.txt")
song.build_steps()
print(f"Total number of steps created: {len(song.steps)}")

# part (f)

TotalTime = song.total_duration(500)
print(round(TotalTime, 1))

# part (g)

song.display_section(1,5)





