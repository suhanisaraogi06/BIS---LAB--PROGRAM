
import random

def fitness(x):
    return x * x

# Initialize parameters
num_wolves = 10
iterations = 50

# Initialize wolf positions
wolves = [random.uniform(-10, 10) for _ in range(num_wolves)]

# Main GWO loop
for iteration in range(iterations):

    # Evaluate and rank wolves
    ranked = sorted(wolves, key=fitness)

    # Identify Alpha, Beta and Delta
    alpha = ranked[0]
    beta = ranked[1]
    delta = ranked[2]

    # Decrease a from 2 to 0
    a = 2 - (2 * iteration / iterations)

    # Update positions of wolves
    new_wolves = []

    for x in wolves:

        # Generate random coefficients
        r1 = random.random()
        r2 = random.random()

        A1 = 2 * a * r1 - a
        C1 = 2 * r2

        r1 = random.random()
        r2 = random.random()

        A2 = 2 * a * r1 - a
        C2 = 2 * r2

        r1 = random.random()
        r2 = random.random()

        A3 = 2 * a * r1 - a
        C3 = 2 * r2

        # Calculate distances from leaders
        D_alpha = abs(C1 * alpha - x)
        D_beta = abs(C2 * beta - x)
        D_delta = abs(C3 * delta - x)

        # Calculate candidate positions
        X1 = alpha - A1 * D_alpha
        X2 = beta - A2 * D_beta
        X3 = delta - A3 * D_delta

        # Update wolf position
        new_x = (X1 + X2 + X3) / 3

        # Keep position within bounds
        new_x = max(-10, min(10, new_x))

        new_wolves.append(new_x)

    wolves = new_wolves

# Find best wolf
best = min(wolves, key=fitness)

# Display result
print("Best solution:", best)
print("Minimum fitness:", fitness(best))
