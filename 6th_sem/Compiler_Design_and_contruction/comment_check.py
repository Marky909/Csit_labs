# Program 1: Test Whether a Given String Is a Valid Comment

def check_comment(s):
    s = s.strip()

    if s.startswith("//"):
        print("Valid single-line comment")

    elif s.startswith("/*") and s.endswith("*/"):
        print("Valid multi-line comment")

    else:
        print("Invalid comment")


s = input("Enter a comment: ")
check_comment(s)
