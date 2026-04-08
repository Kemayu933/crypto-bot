# Integrated Signal Engine v2 (Scoring Based)

def calculate_score(confidence, trend, volume):
    score = 0

    score += confidence * 0.5
    score += trend * 0.3
    score += volume * 0.2

    return score


def validate_score(score):
    if not isinstance(score, (int, float)):
        return False

    if score < -1 or score > 2:
        return False

    return True


def decision(score):
    if score > 0.7:
        return "STRONG_ENTRY"
    elif score > 0.4:
        return "WEAK_ENTRY"
    else:
        return "NO_TRADE"


def run_engine(confidence, trend, volume):
    score = calculate_score(confidence, trend, volume)

    if not validate_score(score):
        return "INVALID_SCORE"

    return decision(score)


# test run
if __name__ == "__main__":
    result = run_engine(0.8, 1, 0.6)
    print("Result:", result)