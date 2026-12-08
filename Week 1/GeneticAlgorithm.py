
import random

def fitness(x):
    return x * x

def decode(chromosome):
    return int("".join(map(str, chromosome)), 2)

def selection(population):
    candidates = random.sample(population, 3)
    return max(candidates, key=lambda c: fitness(decode(c)))

def crossover(p1, p2):
    point = random.randint(1, 4)

    c1 = p1[:point] + p2[point:]
    c2 = p2[:point] + p1[point:]

    return c1, c2

def mutation(chromosome):
    for i in range(5):
        if random.random() < 0.02:
            chromosome[i] = 1 - chromosome[i]

    return chromosome


# Initialize population
population = [
    [random.randint(0, 1) for j in range(5)]
    for i in range(10)
]

# Main Genetic Algorithm
for generation in range(50):
    new_population = []

    # Elitism: preserve the best chromosome
    best = max(population, key=lambda c: fitness(decode(c)))
    new_population.append(best[:])

    while len(new_population) < 10:
        p1 = selection(population)
        p2 = selection(population)

        # Crossover
        if random.random() < 0.8:
            c1, c2 = crossover(p1, p2)
        else:
            c1, c2 = p1[:], p2[:]

        # Mutation
        c1 = mutation(c1)
        c2 = mutation(c2)

        new_population.extend([c1, c2])

    population = new_population[:10]

# Find best solution
best = max(population, key=lambda c: fitness(decode(c)))

print("Best chromosome:", best)
print("Best x:", decode(best))
print("Maximum fitness:", fitness(decode(best)))
