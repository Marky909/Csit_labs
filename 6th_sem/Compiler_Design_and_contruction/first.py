# lab 6 Compute FIRST of a Given Grammar


def first(symbol):
    if symbol not in grammar:
        return {symbol}

    if symbol in visited:
        return set()

    visited.add(symbol)
    result = set()

    for production in grammar[symbol]:
        if production == ["ε"]:
            result.add("ε")
            continue

        for s in production:
            result.update(first(s) - {"ε"})

            if "ε" not in first(s):
                break
        else:
            result.add("ε")

    visited.remove(symbol)
    return result


grammar = {}

n = int(input("Enter number of productions: "))

for i in range(n):
    line = input("Enter production: ")
    left, right = line.split("->")
    grammar[left.strip()] = [
        p.strip().split() for p in right.split("|")
    ]

for nt in grammar:
    visited = set()
    print("FIRST(" + nt + ") =", first(nt))
