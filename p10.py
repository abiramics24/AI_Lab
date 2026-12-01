# Convert FOL statement:
# ∀x (P(x) -> (Q(x) AND R(x)))
# into CNF

print("First Order Logic:")
print("forall x (P(x) -> (Q(x) AND R(x)))")

# Step 1: Eliminate implication
print("\nStep 1: Eliminate implication")
print("forall x (~P(x) OR (Q(x) AND R(x)))")

# Step 2: Distribute OR over AND
print("\nStep 2: Distribute OR over AND")
print("forall x ((~P(x) OR Q(x)) AND (~P(x) OR R(x)))")

# Step 3: Remove universal quantifier
print("\nStep 3: Remove universal quantifier")
print("(~P(x) OR Q(x)) AND (~P(x) OR R(x))")

print("\nCNF:")
print("(~P(x) OR Q(x)) AND (~P(x) OR R(x))")