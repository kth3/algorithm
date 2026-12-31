n = int(input())
ans = 0

for _ in range(n):
    a, b, c = map(int, input().split())

    if a == b == c:
        cost = 10000 + a * 1000
    elif a == b or a == c:
        cost = 1000 + a * 100
    elif b == c:
        cost = 1000 + b * 100
    else:
        cost = max(a, b, c) * 100

    if cost > ans:
        ans = cost

print(ans)