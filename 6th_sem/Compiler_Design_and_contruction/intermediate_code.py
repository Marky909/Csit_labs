# lab 10: Intermediate Code Generation

def precedence(op):
    if op in ["*", "/"]:
        return 2
    if op in ["+", "-"]:
        return 1
    return 0


expression = input("Enter expression: ")

left, right = expression.split("=")

# Convert infix to postfix
postfix = []
stack = []

tokens = right.replace("+", " + ").replace("-", " - ")
tokens = tokens.replace("*", " * ").replace("/", " / ")
tokens = tokens.split()

for token in tokens:

    if token.isalnum():
        postfix.append(token)

    elif token in ["+", "-", "*", "/"]:

        while stack and precedence(stack[-1]) >= precedence(token):
            postfix.append(stack.pop())

        stack.append(token)

while stack:
    postfix.append(stack.pop())


# Generate three-address code
stack = []
count = 1

print("\nIntermediate Code:")

for token in postfix:

    if token in ["+", "-", "*", "/"]:

        b = stack.pop()
        a = stack.pop()

        temp = "t" + str(count)
        count += 1

        print(temp, "=", a, token, b)
        stack.append(temp)

    else:
        stack.append(token)

print(left.strip(), "=", stack.pop())
