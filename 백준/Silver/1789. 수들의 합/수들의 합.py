S = int(input())

total = 0
num = 0  

while total + (num + 1) <= S:
    num += 1
    total += num

print(num)