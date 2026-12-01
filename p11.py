# Knowledge Base using First Order Logic and Forward Chaining

facts = [
    ("Human", "Socrates"),
    ("Mortal", "Plato")
]

# Rules: (antecedents, consequent)
rules = [
    ([("Human", "?x")], ("Mortal", "?x")),
    ([("Mortal", "?x")], ("Dies", "?x"))
]


def match(pattern, fact, substitution):
    if pattern[0] != fact[0]:
        return None

    for p, f in zip(pattern[1:], fact[1:]):
        if p.startswith("?"):
            if p in substitution and substitution[p] != f:
                return None
            substitution[p] = f
        elif p != f:
            return None

    return substitution


def forward_chaining(facts, rules, query):
    facts = list(facts)

    while True:
        new_facts = []

        for antecedents, consequent in rules:
            substitutions = [{}]

            for antecedent in antecedents:
                updated = []

                for substitution in substitutions:
                    for fact in facts:
                        result = match(antecedent, fact, substitution.copy())

                        if result is not None:
                            updated.append(result)

                substitutions = updated

            for substitution in substitutions:
                new_fact = tuple(
                    substitution.get(arg, arg)
                    for arg in consequent
                )

                if new_fact not in facts and new_fact not in new_facts:
                    new_facts.append(new_fact)

        if not new_facts:
            break

        facts.extend(new_facts)
        print("New facts:", new_facts)

        if query in facts:
            return True

    return query in facts


# Query
query = ("Mortal", "Socrates")

if forward_chaining(facts, rules, query):
    print("\nQuery proved:", query)
else:
    print("\nQuery not proved:", query)