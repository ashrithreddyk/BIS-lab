import random
import math

# Cities (x, y coordinates)
cities = [(0, 0), (2, 3), (5, 2), (6, 6), (1, 5)]

# GA parameters
population_size = 10
generations = 50
mutation_rate = 0.1

# Calculate distance
def distance(a, b):
    return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)

# Calculate route fitness (total distance)
def fitness(route):
    total = 0
    for i in range(len(route)):
        total += distance(
            cities[route[i]],
            cities[route[(i+1) % len(route)]]
        )
    return total

# Initialize population
population = []

for i in range(population_size):
    route = list(range(len(cities)))
    random.shuffle(route)
    population.append(route)

# Genetic Algorithm
for g in range(generations):

    population.sort(key=fitness)

    # Keep the best route
    new_population = [population[0][:]]

    while len(new_population) < population_size:

        # Select parents
        p1 = random.choice(population[:5])
        p2 = random.choice(population[:5])

        # Crossover
        point = random.randint(1, len(cities)-1)
        child = p1[:point]

        for city in p2:
            if city not in child:
                child.append(city)

        # Mutation
        if random.random() < mutation_rate:
            a, b = random.sample(range(len(cities)), 2)
            child[a], child[b] = child[b], child[a]

        new_population.append(child)

    population = new_population

# Best route
best = min(population, key=fitness)

print("Best Route:", [x+1 for x in best] + [best[0]+1])
print("Shortest Distance:", round(fitness(best), 2))
