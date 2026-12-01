from itertools import product

# Knowledge Base:
# 1. P -> Q
# 2. Q -> R
# 3. P is true

# Query: R

symbols = ['P', 'Q', 'R']

def check_kb(P, Q, R):
    return ((not P or Q) and
            (not Q or R) and
            P)


def check_query(R):
    return R


entails = True

for values in product([False, True], repeat=3):
    P, Q, R = values

    if check_kb(P, Q, R):
        print("Model satisfying KB:", values)

        if not check_query(R):
            entails = False

if entails:
    print("\nKB entails the query (KB |= R)")
else:
    print("\nKB does not entail the query")