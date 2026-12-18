import sys

input = sys.stdin.readline

n, m = map(int, input().split())
arr = list(map(int, input().split()))

prefix = [0] * (n + 1)
for idx in range(n):
    prefix[idx + 1] = prefix[idx] + arr[idx]

out = []
for _ in range(m):
    i, j = map(int, input().split())
    out.append(str(prefix[j] - prefix[i - 1]))

print("\n".join(out))