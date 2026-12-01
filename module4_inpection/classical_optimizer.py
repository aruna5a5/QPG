
from itertools import combinations

risk = [95, 75, 40, 90, 30]
cost = [20, 15, 10, 25, 8]

budget = 45
best_risk = -1
best_selection = None

n = len(risk)

for size in range(n + 1):
    for selection in combinations(range(n), size):

        total_cost = sum(cost[i] for i in selection)
        total_risk = sum(risk[i] for i in selection)

        if total_cost <= budget:
            if total_risk > best_risk:
                best_risk = total_risk
                best_selection = selection

print("Best selected segments:", best_selection)
print("Risk covered:", best_risk)
