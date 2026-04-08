# Forward Testing Simulation

import random


def generate_market_data():
    return {
        "confidence": random.uniform(0, 1),
        "trend": random.choice([-1, 0, 1]),
        "volume": random.uniform(0, 1),
        "balance": 1000
    }


def calculate_score(confidence, trend, volume):
    return confidence * 0.5 + trend * 0.3 + volume * 0.2


def decision(score):
    if score > 0.7:
        return "STRONG_ENTRY"
    elif score > 0.4:
        return "WEAK_ENTRY"
    else:
        return "NO_TRADE"


# simulation
results = {
    "STRONG_ENTRY": 0,
    "WEAK_ENTRY": 0,
    "NO_TRADE": 0
}

for i in range(100):
    data = generate_market_data()
    score = calculate_score(data["confidence"], data["trend"], data["volume"])
    action = decision(score)

    results[action] += 1

print("Simulation Results:")
print(results)