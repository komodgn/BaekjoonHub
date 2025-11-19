N = int(input())
if N < 3:
    print(1)
    exit(0)

# dp[i] = i자리 이친수 개수
dp = [0] * (N + 1)
dp[1] = 1

for i in range(2, N + 1):
    dp[i] = dp[i-2] + dp[i-1]

print(dp[N])