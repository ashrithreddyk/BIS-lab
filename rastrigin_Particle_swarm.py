import random
import math

# PSO parameters
particles = 10
iterations = 50
w = 0.5
c1 = 1.5
c2 = 1.5

# Rastrigin function
def fitness(x):
    return 20 + x[0]**2 + x[1]**2 - 10 * (
        math.cos(2 * math.pi * x[0]) +
        math.cos(2 * math.pi * x[1])
    )

# Initialize particle positions
positions = [
    [random.uniform(-5.12, 5.12),
     random.uniform(-5.12, 5.12)]
    for i in range(particles)
]

# Initialize velocities
velocities = [
    [random.uniform(-1, 1),
     random.uniform(-1, 1)]
    for i in range(particles)
]

# Personal and global best
pbest = [p[:] for p in positions]
gbest = min(pbest, key=fitness)[:]

# PSO algorithm
for t in range(iterations):
    for i in range(particles):
        for d in range(2):

            r1 = random.random()
            r2 = random.random()

            velocities[i][d] = (
                w * velocities[i][d]
                + c1 * r1 * (pbest[i][d] - positions[i][d])
                + c2 * r2 * (gbest[d] - positions[i][d])
            )

            positions[i][d] += velocities[i][d]

            positions[i][d] = max(-5.12, min(5.12, positions[i][d]))

        # Update personal best
        if fitness(positions[i]) < fitness(pbest[i]):
            pbest[i] = positions[i][:]

        # Update global best
        if fitness(positions[i]) < fitness(gbest):
            gbest = positions[i][:]

# Display result
print("Best Position:", gbest)
print("Minimum Value:", round(fitness(gbest), 4))
