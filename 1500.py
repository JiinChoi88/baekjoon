a, b = map(int, input().split())
# 10 3 -> 36
arr = [0]*b
c = 0
for i in range(0,a,1):
    if b == 1:
        break
    if (i+1)%b == 1:
        c = 0
    
    arr[c] += 1
    c += 1

answer = 1
if b == 1:
    print(a)
else:
    for i in range(0,b,1):
        answer *= arr[i]
    print(answer)