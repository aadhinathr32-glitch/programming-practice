n = int(input("Enter the number of coin types : "))
coins = list(map(int, input("Enter the coin values : ").split()))
amount = int(input("Enter the amount : "))

infinity = amount + 1
dp = [infinity] * (amount + 1)
dp[0] = 0

for current in range(1, amount + 1):
    for coin in coins:
        if coin <= current:
            dp[current] = min(dp[current], dp[current - coin] + 1)

print(-1 if dp[amount] == infinity else dp[amount])
