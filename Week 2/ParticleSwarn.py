
import random

def fitness(x):
    return x * x

# Initialize particles
num_particles = 10
particles = [random.uniform(-10, 10) for _ in range(num_particles)]

# Initialize velocities
velocities = [random.uniform(-1, 1) for _ in range(num_particles)]

# Initialize personal best positions
pbest = particles[:]

# Initialize global best position
gbest = max(pbest, key=fitness)

# PSO parameters
w = 0.5
c1 = 1.5
c2 = 1.5
iterations = 50

# Main PSO loop
for iteration in range(iterations):

    for i in range(num_particles):

        r1 = random.random()
        r2 = random.random()

        # Update velocity
        velocities[i] = (
            w * velocities[i]
            + c1 * r1 * (pbest[i] - particles[i])
            + c2 * r2 * (gbest - particles[i])
        )

        # Update position
        particles[i] = particles[i] + velocities[i]

        # Evaluate fitness
        if fitness(particles[i]) > fitness(pbest[i]):
            pbest[i] = particles[i]

        # Update global best
        if fitness(pbest[i]) > fitness(gbest):
            gbest = pbest[i]

# Display best solution
print("Best position:", gbest)
print("Maximum fitness:", fitness(gbest))
