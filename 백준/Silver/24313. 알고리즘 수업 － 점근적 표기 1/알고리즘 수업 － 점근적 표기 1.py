a1, a0 = map(int, input().split())
c = int(input())
n = int(input())
def f(x):
  return a1 * x + a0
print(int(a1 <= c and f(n) <= c * n))