import math
import random

data = [2, 3, 4, 10, 11, 12]
k = 2          
n_nests = 10   
pa = 0.25    
iterations = 50

# 1. Fitness Function: Total distance from points to nearest center
def get_error(centers):
    return sum(min(abs(x - c) for c in centers) for x in data)

# 2. Levy Flight step
def levy_step():
    u = random.gauss(0, 1)
    v = abs(random.gauss(0, 1))
    return u / (v ** (1 / 1.5))

# 3. Initialize random cluster centers
nests = [[random.uniform(min(data), max(data)) for _ in range(k)] for _ in range(n_nests)]

# 4. Main Cuckoo Search Loop
for _ in range(iterations):
    i = random.randint(0, n_nests - 1)
    new_nest = [max(min(data), min(max(data), c + 0.1 * levy_step())) for c in nests[i]]
    j = random.randint(0, n_nests - 1)
    if get_error(new_nest) < get_error(nests[j]):
        nests[j] = new_nest
    nests.sort(key=get_error)
    for idx in range(int(n_nests * (1 - pa)), n_nests):
        nests[idx] = [random.uniform(min(data), max(data)) for _ in range(k)]

# 5. Get best result and sort centers
best_centers = sorted(min(nests, key=get_error))
best_error = get_error(best_centers)

print(f"Best Cluster Centers: [{best_centers[0]:.3f},{best_centers[1]:.3f}]")
print(f"Clustering Error: {best_error:.3f}")

for x in data:
    cluster = 1 if abs(x - best_centers[0]) < abs(x - best_centers[1]) else 2
    print(f"{x} belongs to cluster {cluster}")
