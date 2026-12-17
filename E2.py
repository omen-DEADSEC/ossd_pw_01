total: float = 100.0
share: float = round(total / 3, 2)
shares: list = [share, share, share]

print("Shares: ", share)
print("Sum: ", sum(shares))
print("Missing Values: ", round(total - sum(shares), 2))