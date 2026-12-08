
import random
import math

def fitness(x):
    return x * x

# Generate a Levy flight step
def levy_flight():
    beta = 1.5

    sigma = (
        math.gamma(1 + beta)
        * math.sin(math.pi * beta / 2)
        / (
            math.gamma((1 + beta) / 2)
            * beta
            * 2 ** ((beta - 1) / 2)
        )
    ) ** (1 / beta)

    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)

    return u / (abs(v) ** (1 / beta))

# Parameters
n = 10
pa = 0.25
alpha = 0.1
iterations = 50

# Initialize nests
nests = [random.uniform(-10, 10) for i in range(n)]

# Find initial best nest
best = min(nests, key=fitness)

# Main Cuckoo Search loop
for iteration in range(iterations):

    # Generate a new solution using Levy flight
    for i in range(n):

        new_solution = (
            nests[i] + alpha * levy_flight() * (nests[i] - best)
        )

        # Keep solution within bounds
        new_solution = max(-10, min(10, new_solution))

        # Select a random nest
        j = random.randrange(n)

        # Replace nest if new solution is better
        if fitness(new_solution) < fitness(nests[j]):
            nests[j] = new_solution

    # Abandon poor nests
    number_to_abandon = int(pa * n)

    worst_nests = sorted(
        range(n),
        key=lambda i: fitness(nests[i]),
        reverse=True
    )

    for i in worst_nests[:number_to_abandon]:
        nests[i] = random.uniform(-10, 10)

    # Update best nest
    current_best = min(nests, key=fitness)

    if fitness(current_best) < fitness(best):
        best = current_best

# Display best solution
print("Best solution:", best)
print("Minimum fitness:", fitness(best))
