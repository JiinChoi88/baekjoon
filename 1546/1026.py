n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

new_a = []
min_num = a[0]
for i in range(0,n,1):
    new_a.append(min(a))
    a.remove(min(a))
new_b = []
max_num = b[0]
for i in range(0,n,1):
    new_b.append(max(b))
    b.remove(max(b))

result = []
for i in range(0,n,1):
    result.append(new_a[i]*new_b[i])

answer = 0
for k in range(0,n,1):
    answer += result[k]

print(answer)