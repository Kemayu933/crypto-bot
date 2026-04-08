# Experiment 003 - Risk Management

def calculate_position_size(balance, risk_per_trade, stop_loss_pct):
    risk_amount = balance * risk_per_trade
    position_size = risk_amount / stop_loss_pct
    return position_size


def apply_stop_loss(entry_price, stop_loss_pct):
    return entry_price * (1 - stop_loss_pct)


# test
balance = 1000
risk_per_trade = 0.02
stop_loss_pct = 0.01

size = calculate_position_size(balance, risk_per_trade, stop_loss_pct)
sl = apply_stop_loss(100, stop_loss_pct)

print("Position Size:", size)
print("Stop Loss:", sl)