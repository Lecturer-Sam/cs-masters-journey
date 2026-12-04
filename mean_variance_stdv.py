""" Data Structures """

import math

class_scores = {
    "Kwame": 78,
    "Ama": 85,
    "Kofi": 62,
    "Abena": 90,
    "Yaw": 55
}

# 1. Extract all scores into a list
scores = list(class_scores.values())

# 2. Compute the Mean
mean = sum(scores) / len(scores)

# 3. Compute Variance using a loop
squared_diffs = []
for score in scores:
    diff = score - mean
    squared_diffs.append(diff ** 2)

variance = sum(squared_diffs) / len(scores)
std_dev = math.sqrt(variance)

print(f"Class Mean: {mean:.2f}")
print(f"Variance: {variance:.2f}")
print(f"Standard Deviation: {std_dev:.2f}")