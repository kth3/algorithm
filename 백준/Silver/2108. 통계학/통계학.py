import sys
input = sys.stdin.readline

n = int(input())
nums = [int(input()) for _ in range(n)]
nums.sort()

s = sum(nums)
avg = int(s / n + 0.5) if s >= 0 else int(s / n - 0.5)
print(avg)

print(nums[n // 2])

freq = {}
for x in nums:
    freq[x] = freq.get(x, 0) + 1

mx = max(freq.values())
modes = [k for k, v in freq.items() if v == mx]
print(modes[1] if len(modes) > 1 else modes[0])

print(nums[-1] - nums[0])