
# Value at Risk (VaR) Calculation

portfolio_value = 1_000_000

confidence_level = 0.95

daily_volatility = 0.02

z_score = 1.645

var = portfolio_value * daily_volatility * z_score

print("Portfolio Value:", portfolio_value)
print("Confidence Level:", confidence_level * 100, "%")
print("Daily VaR:", round(var, 2), "TL")
