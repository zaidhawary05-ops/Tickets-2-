import os

if os.path.exists("grades.txt"):
   with open("grades.txt","r") as f:
     d = f.read()
     print(d)
else:
    print("error")

