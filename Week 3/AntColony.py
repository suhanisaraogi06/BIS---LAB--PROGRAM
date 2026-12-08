
import random

# Distance between cities
distances = [
    [0,  2,  5,  7],
    [2,  0,  4,  6],
    [5,  4,  0,  3],
    [7,  6,  3,  0]
]

num_cities = 4
num_ants = 10
iterations = 50

alpha = 1
beta = 2
rho = 0.5
Q = 100

# Initialize pheromone trails
pheromone = [
    [1.0 for j in range(num_cities)]
    for i in range(num_cities)
]

best_route = None
best_distance = float('inf')

# Main ACO loop
for iteration in range(iterations):

    all_routes = []

    for ant in range(num_ants):

        route = [random.randint(0, num_cities - 1)]

        # Construct a complete route
        while len(route) < num_cities:

            current = route[-1]
            unvisited = [
                city for city in range(num_cities)
                if city not in route
            ]

            probabilities = []

            for city in unvisited:
                tau = pheromone[current][city] ** alpha
                eta = (1 / distances[current][city]) ** beta
                probabilities.append(tau * eta)

            total = sum(probabilities)
            probabilities = [p / total for p in probabilities]

            next_city = random.choices(
                unvisited, weights=probabilities
            )[0]

            route.append(next_city)

        # Calculate total route distance
        total_distance = sum(
            distances[route[i]][route[i + 1]]
            for i in range(num_cities - 1)
        )

        total_distance += distances[route[-1]][route[0]]

        all_routes.append((route, total_distance))

        if total_distance < best_distance:
            best_distance = total_distance
            best_route = route[:]

    # Evaporate pheromones
    for i in range(num_cities):
        for j in range(num_cities):
            pheromone[i][j] *= (1 - rho)

    # Deposit pheromones
    for route, distance in all_routes:
        deposit = Q / distance

        for i in range(num_cities - 1):
            a = route[i]
            b = route[i + 1]

            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

        # Return to starting city
        a = route[-1]
        b = route[0]

        pheromone[a][b] += deposit
        pheromone[b][a] += deposit

# Display best route
print("Best route:", best_route + [best_route[0]])
print("Shortest distance:", best_distance)
