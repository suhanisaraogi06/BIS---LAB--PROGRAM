import random

def fitness(x):
    return x * x


def mutation(x):
    change = random.randint(-1, 1)
    new_x = x + change

    new_x = max(0, min(10, new_x))

    return new_x


population = [2, 4, 6, 9]
generations = 20

for i in range(generations):
    population.sort(key=fitness, reverse=True)

    best = population[:2]
    new_population = best.copy()

    while len(new_population) < 4:
        parent = random.choice(best)
        child = mutation(parent)
        new_population.append(child)

    population = new_population


best_solution = max(population, key=fitness)

print("Best solution:", best_solution)
print("Maximum fitness:", fitness(best_solution))