n, m = map(int,input().split())
a = set(map(int, input().split()))
b = set(map(int, input().split()))

count = 0

for x in a:
    if x not in b:
        count += 1

for x in b:
    if x not in a:
        count += 1

print(count)
