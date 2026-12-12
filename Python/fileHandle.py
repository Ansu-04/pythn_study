import os
from pathlib import Path
'''
f = open("E://student/Anshik Vishwakarma/new.txt", "x")
'''
'''
with open("hello.txt", "a") as f:
  f.write("\nWoops! I have deleted the content!")
'''
'''
with open("hello.txt") as f:
  print(f.read())
  print(f.readline())
'''
'''
f = open("hello.txt", "r")

print(f.readline())
'''
'''
with open("hello.txt") as f:
  for x in f:
    print(x)
'''
'''
f = "Anshik.V/mynewfile"
os.makedirs(f,exist_ok=True)
'''
'''
if os.path.exists("helloo.txt"):
  os.remove("helloo.txt")
else:
  print("The file does not exist")
'''
'''
folder = Path("myfile")
folder.mkdir(parents=True,exist_ok=True)
'''
