import random
import math

def objective(x):
    return x * x   # Function to minimize


def simulated_annealing():
    current = random.randint(-10, 10)
    best = current

    temperature = 100
    cooling_rate = 0.95

    while temperature > 0.1:
        neighbor = current + random.choice([-1, 1])

        current_cost = objective(current)
        neighbor_cost = objective(neighbor)

        if neighbor_cost < current_cost:
            current = neighbor
        else:
            probability = math.exp(
                (current_cost - neighbor_cost) / temperature
            )

            if random.random() < probability:
                current = neighbor

        if objective(current) < objective(best):
            best = current

        temperature *= cooling_rate

    return best


result = simulated_annealing()

print("Best solution:", result)
print("Minimum value:", objective(result))