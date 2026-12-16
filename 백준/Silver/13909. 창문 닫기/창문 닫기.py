import sys

n = int(sys.stdin.readline().strip())
cnt = 0
i = 1
while i * i <= n:
    cnt += 1
    i += 1

print(cnt)