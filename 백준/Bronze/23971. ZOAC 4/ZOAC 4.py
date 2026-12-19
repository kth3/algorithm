H, W, N, M = map(int, input().split())

r = 1 + (H - 1) // (N + 1)
c = 1 + (W - 1) // (M + 1)

print(r * c)