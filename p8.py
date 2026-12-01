def negate(literal):
    if literal.startswith("~"):
        return literal[1:]
    return "~" + literal


def resolve(c1, c2):
    resolvents = []

    for literal in c1:
        if negate(literal) in c2:
            new_clause = (c1 - {literal}) | (c2 - {negate(literal)})
            resolvents.append(new_clause)

    return resolvents


def resolution(kb, query):
    clauses = [set(c) for c in kb]

    # Add negation of query
    clauses.append({negate(query)})

    print("Initial clauses:")
    for c in clauses:
        print(c)

    while True:
        new_clauses = []

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):
                resolvents = resolve(clauses[i], clauses[j])

                for res in resolvents:
                    if not res:
                        print("\nEmpty clause derived!")
                        print("Query is proved.")
                        return True

                    if res not in clauses and res not in new_clauses:
                        new_clauses.append(res)

        if not new_clauses:
            print("\nNo contradiction found.")
            print("Query cannot be proved.")
            return False

        print("\nNew clauses:", new_clauses)
        clauses.extend(new_clauses)


# Knowledge Base:
# P -> Q
# Q -> R
# P

kb = [
    {"~P", "Q"},
    {"~Q", "R"},
    {"P"}
]

query = "R"

resolution(kb, query)