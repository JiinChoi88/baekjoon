MOD = 100999
MAX = 2000
dp = [0] * (MAX + 1)
dp[0] = 1

for k in range(1, MAX + 1):
    for s in range(MAX, k - 1, -1):
        dp[s] = (dp[s] + dp[s - k]) % MOD

t = int(input())
for _ in range(t):
    print(dp[int(input())])