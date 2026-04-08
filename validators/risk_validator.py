def validate_position_size(size):
    if size <= 0:
        return False
    if size > 100000:  # batas aman dummy
        return False
    return True


def validate_stop_loss(sl_price, entry_price):
    if sl_price >= entry_price:
        return False
    return True