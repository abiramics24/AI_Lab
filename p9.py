def is_variable(x):
    return x.islower()


def unify(x, y, substitution):
    if x == y:
        return substitution

    if is_variable(x):
        substitution[x] = y
        return substitution

    if is_variable(y):
        substitution[y] = x
        return substitution

    return None


def unify_predicates(p1, args1, p2, args2):
    if p1 != p2:
        return None

    if len(args1) != len(args2):
        return None

    substitution = {}

    for x, y in zip(args1, args2):
        result = unify(x, y, substitution)

        if result is None:
            return None

    return substitution


# Input
p1 = input("Enter first predicate: ")
args1 = input("Enter arguments of first predicate: ").split()

p2 = input("Enter second predicate: ")
args2 = input("Enter arguments of second predicate: ").split()

result = unify_predicates(p1, args1, p2, args2)

if result is not None:
    print("Unification successful!")
    print("Substitution:", result)
else:
    print("Unification failed!")