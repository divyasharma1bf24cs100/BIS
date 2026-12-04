import random

# Air quality data: PM2.5, PM10
data = [[20, 30], [40, 50], [60, 70]]

# Actual AQI values
aqi = [40, 80, 120]

# Create random chromosomes
population = [[random.random(), random.random()] for i in range(6)]

# Genetic Algorithm
for i in range(20):

    # Calculate fitness
    population.sort(key=lambda c: sum(abs(c[0]*data[j][0] + c[1]*data[j][1] - aqi[j])
                                      for j in range(3)))

    # Select best parents
    parents = population[:3]

    new_population = parents.copy()

    # Crossover
    while len(new_population) < 6:
        p1, p2 = random.sample(parents, 2)
        child = [(p1[0]+p2[0])/2, (p1[1]+p2[1])/2]

        # Mutation
        if random.random() < 0.3:
            child[random.randint(0, 1)] = random.random()

        new_population.append(child)

    population = new_population

# Best chromosome
best = population[0]

# Estimate AQI
pm25 = float(input("Enter PM2.5: "))
pm10 = float(input("Enter PM10: "))

result = best[0]*pm25 + best[1]*pm10

print("Estimated AQI:", round(result, 2))
