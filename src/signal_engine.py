# Integration: signal + validation

def evaluate_signal(confidence):
    if confidence > 0.7:
        return "STRONG_ENTRY"
    elif confidence > 0.5:
        return "WEAK_ENTRY"
    else:
        return "NO_TRADE"


def validate_signal_output(signal):
    allowed = ["STRONG_ENTRY", "WEAK_ENTRY", "NO_TRADE"]
    return signal in allowed


def run_engine(confidence):
    signal = evaluate_signal(confidence)

    if not validate_signal_output(signal):
        return "INVALID_SIGNAL"

    return signal


# test run
if __name__ == "__main__":
    result = run_engine(0.8)
    print("Result:", result)