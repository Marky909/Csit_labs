# lab 7: Compute FOLLOW of a Given Grammar


def first(symbol):
    if symbol not in grammar:
        return {symbol}

    result = set()

    for production in grammar[symbol]:
        if production == ["ε"]:
            result.add("ε")
            continue

        for s in production:
            f = first(s)
            result.update(f - {"ε"})

            if "ε" not in f:
                break
        else:
            result.add("ε")

    return result


def compute_follow():
    follow = {nt: set() for nt in grammar}
    start = list(grammar.keys())[0]
    follow[start].add("$")

    changed = True

    while changed:
        changed = False

        for nt in grammar:
            for production in grammar[nt]:

                for i, symbol in enumerate(production):

                    if symbol not in grammar:
                        continue

                    old = len(follow[symbol])

                    remaining = production[i + 1:]
                    first_next = set()

                    if remaining:
                        for s in remaining:
                            f = first(s)
                            first_next.update(f - {"ε"})

                            if "ε" not in f:
                                break
                        else:
                            first_next.add("ε")

                    else:
                        first_next.add("ε")

                    follow[symbol].update(first_next - {"ε"})

                    if "ε" in first_next:
                        follow[symbol].update(follow[nt])

                    if len(follow[symbol]) > old:
                        changed = True

    return follow


grammar = {}

n = int(input("Enter number of productions: "))

for i in range(n):
    line = input("Enter production: ")
    left, right = line.split("->")
    grammar[left.strip()] = [
        p.strip().split() for p in right.split("|")
    ]

result = compute_follow()

for nt in grammar:
    print("FOLLOW(" + nt + ") =", result[nt])
