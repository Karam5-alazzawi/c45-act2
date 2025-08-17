class student:
    grade = 9 
    name = "Karam"
    def introduce(self):
        print("hi im a student")
    def details(self):
        print("my name is", self.name)
        print("and im in grade", self.grade)

ob = student()
ob.introduce()
ob.details()