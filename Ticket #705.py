class Stu:
 def __init__(self,name,grade):
     self.name=name
     self.grade=[55,66]
 def gpa(self):
     return sum(self.grade)/len(self.grade)
