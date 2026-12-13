print("Hello, 小L")

for i in range(3):
    print("第", i + 1, "次")

class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def is_pass(self):
        return self.score >= 60

s = Student("小L", 82)
print(s.name, s.score, s.is_pass())