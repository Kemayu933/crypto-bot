# Experiment 002 - Multi Signal Scoring

def calculate_score(confidence, trend, volume):
    score = 0

    score += confidence * 0.5
    score += trend * 0.3
    score += volume * 0.2

    return score


def decision(score):
    if score > 0.7:
        return "STRONG_ENTRY"
    elif score > 0.4:
        return "WEAK_ENTRY"
    else:
        return "NO_TRADE"


# test
score = calculate_score(0.8, 1, 0.6)
print("Score:", score)
print("Decision:", decision(score))