arr = list(map(int, input().split()))
arr.sort()
cnt = 0
for i in range(1,3):
    if arr[i] == arr[i-1]:
        cnt += 1

if cnt == 2:
    print(10000+arr[0]*1000)
elif cnt == 1:
    print(1000+arr[1]*100)
else:
    print(arr[2]*100)