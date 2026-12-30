# lab 11:Final Code Generation

n = int(input("Enter number of instructions: "))

print("Enter intermediate code:")

code = []

for i in range(n):
    code.append(input())

print("\nTarget Code:")

for line in code:

    result, expression = line.split("=")
    result = result.strip()
    expression = expression.strip()

    parts = expression.split()

    if len(parts) == 1:
        print("LOAD R0,", parts[0])
        print("STORE", result + ", R0")

    else:
        a, op, b = parts

        print("LOAD R0,", a)

        if op == "+":
            print("ADD R0,", b)

        elif op == "-":
            print("SUB R0,", b)

        elif op == "*":
            print("MUL R0,", b)

        elif op == "/":
            print("DIV R0,", b)

        print("STORE", result + ", R0")
