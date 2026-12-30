# Program 5: Implement a Lexical Analyzer



import re

keywords = ["int", "float", "char", "if", "else",
            "while", "for", "return", "void"]

tokens = []
symbol_table = []

code = input("Enter source code: ")

pattern = r"//[^\n]*|/\*[\s\S]*?\*/|\d+|[a-zA-Z_]\w*|==|!=|<=|>=|\+\+|--|[+\-*/=<>]|[();{},]|\s+|."

for word in re.findall(pattern, code):

    if word.isspace() or word.startswith("//") or word.startswith("/*"):
        continue

    elif word in keywords:
        tokens.append(("KEYWORD", word))

    elif word.isdigit():
        tokens.append(("NUMBER", word))

    elif word[0].isalpha() or word[0] == "_":

        if word not in symbol_table:
            symbol_table.append(word)

        index = symbol_table.index(word) + 1
        tokens.append(("IDENTIFIER", word, index))

    elif word in ["+", "-", "*", "/", "=", "==", "!=", "<", ">", "<=", ">=", "++", "--"]:
        tokens.append(("OPERATOR", word))

    elif word in ["(", ")", ";", "{", "}", ","]:
        tokens.append(("SEPARATOR", word))

    else:
        tokens.append(("ERROR", word))


print("\nTokens:")
for token in tokens:
    print(token)

print("\nSymbol Table:")
for i, name in enumerate(symbol_table, 1):
    print(i, name)


print("\nLexical Errors:")
errors = [t for t in tokens if t[0] == "ERROR"]

if errors:
    for error in errors:
        print("Invalid symbol:", error[1])
else:
    print("No errors")
