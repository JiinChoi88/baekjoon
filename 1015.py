n = int(input())
a = list(map(int, input().split()))

order = sorted(range(n), key=lambda i: (a[i], i))

p = [0] * n
for rank, idx in enumerate(order):
    p[idx] = rank

print(*p)