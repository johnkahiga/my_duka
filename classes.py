class Student:
    def __init__(self,name,student_no,course):
        self.name=name
        self.student_no=student_no
        self.course=course

    def study(self,unit):
        print(f"{self.name} studies {unit}")
    
    def eats(self,unit):
        print(f"{self.name} eats {unit}")

    def plays(self,unit):
        print(f"{self.name} plays {unit}")
    
    def get_details(self):
        print('User details')
        print(f"Name:{self.name} -student No:{self.student_no}-Course: {self.course}")
        print("------------------")

student1=Student("Jack","S001","Computer Science")
print(type(student1))
print(student1)
student1.get_details()

student2=Student("John","S002","Architect")
print(student2)
student2.get_details()
student1.study("Computer Science")
student2.eats("Chapati")
student1.plays("Rugby")