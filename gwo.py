import random

# Time and contamination levels
time = [1, 2, 3, 4, 5]
data = [10, 20, 30, 40, 50]

# Fitness function
def fitness(rate):
    error = 0
    for i in range(5):
        error += (data[i] - rate * time[i]) ** 2
    return error

# Initialize wolves
wolves = [random.uniform(1, 20) for i in range(5)]

# GWO algorithm
for i in range(20):

    wolves.sort(key=fitness)

    alpha = wolves[0]
    beta = wolves[1]
    delta = wolves[2]

    new_wolves = []

    for wolf in wolves:
        new = (alpha + beta + delta + wolf) / 4
        new_wolves.append(new)

    wolves = new_wolves

# Best result
best = min(wolves, key=fitness)

print("Contamination spreading rate:", round(best, 2), "units/hour")
print("Fitness error:", round(fitness(best), 2))

# Predict after 6 hours
print("Contamination after 6 hours:", round(best * 6, 2))
