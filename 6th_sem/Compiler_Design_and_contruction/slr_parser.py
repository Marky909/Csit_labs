# lab 9: Construct SLR(1) Parsing Table and Check String Acceptance or Rejection


from collections import deque

grammar = [
    ("S'", ["S"]),
    ("S", ["C", "C"]),
    ("C", ["c", "C"]),
    ("C", ["d"])
]

nonterminals = {"S'", "S", "C"}
terminals = {"c", "d", "$"}

def closure(items):
    result = set(items)

    while True:
        new_items = set(result)

        for p, dot in result:
            left, right = grammar[p]

            if dot < len(right):
                symbol = right[dot]

                if symbol in nonterminals:
                    for i, (nt, _) in enumerate(grammar):
                        if nt == symbol:
                            new_items.add((i, 0))

        if new_items == result:
            return result

        result = new_items


def goto(items, symbol):
    moved = set()

    for p, dot in items:
        right = grammar[p][1]

        if dot < len(right) and right[dot] == symbol:
            moved.add((p, dot + 1))

    return closure(moved) if moved else set()


# Generate LR(0) states
states = [closure({(0, 0)})]
transitions = {}

i = 0

while i < len(states):
    for symbol in terminals | nonterminals:
        new_state = goto(states[i], symbol)

        if new_state:
            if new_state not in states:
                states.append(new_state)

            transitions[(i, symbol)] = states.index(new_state)

    i += 1


# FOLLOW sets for the given grammar
follow = {
    "S": {"$"},
    "C": {"c", "d", "$"}
}

action = {}
goto_table = {}

# Construct SLR parsing table
for (state, symbol), next_state in transitions.items():

    if symbol in terminals:
        action[(state, symbol)] = ("S", next_state)
    else:
        goto_table[(state, symbol)] = next_state


for state, items in enumerate(states):
    for p, dot in items:

        left, right = grammar[p]

        if dot == len(right):

            if p == 0:
                action[(state, "$")] = ("ACCEPT",)

            else:
                for symbol in follow[left]:
                    action[(state, symbol)] = ("R", p)


print("SLR Parsing Table")
print("ACTION:", action)
print("GOTO:", goto_table)


# Check input string
string = input("\nEnter input string: ").split()
string.append("$")

stack = [0]
i = 0

while True:

    state = stack[-1]
    symbol = string[i]

    operation = action.get((state, symbol))

    if operation is None:
        print("String Rejected")
        break

    if operation[0] == "ACCEPT":
        print("String Accepted")
        break

    elif operation[0] == "S":
        stack.append(operation[1])
        i += 1

    elif operation[0] == "R":
        p = operation[1]
        left, right = grammar[p] 

        for _ in right:
            stack.pop()

        new_state = goto_table.get((stack[-1], left))

        if new_state is None:
            print("String Rejected")
            break

        stack.append(new_state)
