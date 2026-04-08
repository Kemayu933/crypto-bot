# Experiment 001 - Confidence Signal Logic

def evaluate_signal(confidence):
    if confidence > 0.7:
        return "STRONG_ENTRY"
    elif confidence > 0.5:
        return "WEAK_ENTRY"
    else:
        return "NO_TRADE"


print(evaluate_signal(0.8))