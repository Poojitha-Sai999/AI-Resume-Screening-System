from src.bias_detector import counterfactual_score_change

orig = 0.42
masked = 0.37

delta, warn = counterfactual_score_change(orig, masked)

print("ORIGINAL:", orig)
print("MASKED:", masked)
print("DELTA:", delta)

print("WARNING:", warn)
