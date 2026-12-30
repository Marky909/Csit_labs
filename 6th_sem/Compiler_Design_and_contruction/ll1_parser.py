# lab 8: Construct LL(1) Parsing Table and Check String Acceptance or Rejection


grammar = {
    "E": [["T", "E'"]],
    "E'": [ ["+", "T", "E'"], ["ε"] ],
    "T": [["id"]]
}

first = {
    "E": {"id"},
    "E'": {"+", "ε"},
    "T": {"id"}
}

follow = {
    "E": {"$"},
    "E'": {"$"},
    "T": {"+", "$"}
}

table = {}

def first_sequence(production):
    result = set()

    for symbol in production:
        if symbol in first:
            result.update(first[symbol] - {"ε"})

            if "ε" not in first[symbol]:
                return result
        else:
            result.add(symbol)
            return result

    result.add("ε")
    return result


# Construct parsing table
for nt in grammar:
    for production in grammar[nt]:

        f = first_sequence(production)

        for terminal in f - {"ε"}:
            table[(nt, terminal)] = production

        if "ε" in f:
            for terminal in follow[nt]:
                table[(nt, terminal)] = production


print("LL(1) Parsing Table:")
for key, value in table.items():
    print(key, "=", value)


# Check input string
string = input("\nEnter input string: ").split()
string.append("$")

stack = ["$", "E"]
i = 0

while stack:

    top = stack[-1]
    current = string[i]

    if top == current == "$":
        print("String Accepted")
        break

    elif top == current:
        stack.pop()
        i += 1

    elif top not in grammar:
        print("String Rejected")
        break

    elif (top, current) in table:
        stack.pop()
        production = table[(top, current)]

        if production != ["ε"]:
            stack.extend(reversed(production))

    else:
        print("String Rejected")
        break
