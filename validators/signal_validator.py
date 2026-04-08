def validate_signal_output(signal):
    allowed = ["STRONG_ENTRY", "WEAK_ENTRY", "NO_TRADE"]
    
    if signal not in allowed:
        return False
    
    return True
def validate_score(score):
    if not isinstance(score, (int, float)):
        return False

    if score < -1 or score > 2:
        return False

    return True

def validate_decision(decision):
    allowed = ["STRONG_ENTRY", "WEAK_ENTRY", "NO_TRADE"]
    return decision in allowed