n, m = map(int,input().split())
a = set(map(int, input().split()))
b = set(map(int, input().split()))

count = 0

for i in range(0,n,1):
        if a[i] in b:
              continue
        else:
              count += 1

for k in range(0,m,1):
      if b[k] in a:
            continue
      else:
            count += 1

print(count)
