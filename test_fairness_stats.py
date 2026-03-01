from src.bias_detector import fairness_statistics

deltas = [0.01, -0.05, 0.02, -0.04]

stats = fairness_statistics(deltas)

print(stats)
