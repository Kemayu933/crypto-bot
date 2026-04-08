from validators.signal_validator import validate_signal_output

def test_valid_signal():
    assert validate_signal_output("STRONG_ENTRY") == True

def test_invalid_signal():
    assert validate_signal_output("INVALID") == False


if __name__ == "__main__":
    test_valid_signal()
    test_invalid_signal()
    print("All tests passed")

    from validators.scoring_validator import validate_score, validate_decision

def test_valid_score():
    assert validate_score(0.8) == True

def test_invalid_score():
    assert validate_score(999) == False

def test_valid_decision():
    assert validate_decision("STRONG_ENTRY") == True

def test_invalid_decision():
    assert validate_decision("BAD") == False
    

if __name__ == "__main__":
    test_valid_score()
    test_invalid_score()
    test_valid_decision()
    test_invalid_decision()
    print("Scoring tests passed")