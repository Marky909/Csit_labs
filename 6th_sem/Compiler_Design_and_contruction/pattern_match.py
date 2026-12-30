# Program 3: Recognize Strings Under a*, a*b+ and abb


import re

s = input("Enter a string: ")

if re.fullmatch(r"a*", s):
    print("Accepted under a*")

elif s == "abb":
    print("Accepted under abb")

elif re.fullmatch(r"a*b+", s):
    print("Accepted under a*b+")

else:
    print("String not recognized")
