# Program 4: Test Whether a Given Identifier Is Valid


keywords = ["int", "float", "char", "if", "else",
            "while", "for", "return", "void"]

s = input("Enter an identifier: ")

if (s and (s[0].isalpha() or s[0] == "_")
        and all(ch.isalnum() or ch == "_" for ch in s)
        and s not in keywords):

    print("Valid identifier")

else:
    print("Invalid identifier")
