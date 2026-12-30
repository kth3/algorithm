k, n, m = map(int, input().split())
rst =  k * n - m
print(0 if rst < 1 else rst)