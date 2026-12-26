t = int(input())

for _ in range(t):
    data = input().split()
    num = float(data[0])
    
    for d in data[1:]:
        if d == '@':
            num *= 3
        elif d == '%':
            num += 5
        elif d == '#':
            num -= 7

    print(f"{num:.2f}")