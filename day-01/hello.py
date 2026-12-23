# day-01/hello.py  - run from the repo folder:  python day-01/hello.p
import platform
from datetime import date

name = "Harsha"         
goal = "learn AI and build AI applications"  

print(f"Hi, I am {name}. Today is {date.today():%d %b %Y}.")
print(f"My goal for this internship: {goal}.")
print("Python version:", platform.python_version())
