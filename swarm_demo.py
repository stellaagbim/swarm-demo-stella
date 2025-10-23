# swarm_demo.py
# Simple swarm movement demo by Stella Agbim

import random
import matplotlib.pyplot as plt

n_agents = 15
agents = [[random.randint(0, 100), random.randint(0, 100)] for _ in range(n_agents)]

for step in range(50):
    for a in agents:
        a[0] += random.choice([-1, 0, 1])
        a[1] += random.choice([-1, 0, 1])
        a[0] = max(0, min(100, a[0]))
        a[1] = max(0, min(100, a[1]))

x = [a[0] for a in agents]
y = [a[1] for a in agents]

plt.scatter(x, y, c="blue")
plt.title("Simple Swarm Movement Demo")
plt.xlabel("x")
plt.ylabel("y")
plt.show()
