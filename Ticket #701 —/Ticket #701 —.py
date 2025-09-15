class Student:
 def __init__(self,user_name:str,ID:int,grades:list[float]):
  self.user_name = user_name
  self.ID = ID
  self.grades = grades
 def gpa(self):
  return sum(self.grades)/len(self.grades)

my_students = Student("zaid",15,[80,90,58])
print(my_students.gpa())

