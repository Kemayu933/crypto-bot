from validators.risk_validator import validate_position_size, validate_stop_loss

def test_valid_size():
    assert validate_position_size(1000) == True

def test_invalid_size():
    assert validate_position_size(-10) == False

def test_valid_sl():
    assert validate_stop_loss(99, 100) == True

def test_invalid_sl():
    assert validate_stop_loss(101, 100) == False


if __name__ == "__main__":
    test_valid_size()
    test_invalid_size()
    test_valid_sl()
    test_invalid_sl()
    print("Risk tests passed")