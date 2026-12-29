arr = [40 if x < 40 else x for x in (int(input()) for _ in range(5))]
print(sum(arr) // len(arr))