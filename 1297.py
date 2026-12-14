import math

d, h, w = map(int, input().split())
k = d / math.sqrt(h * h + w * w)
print(int(h * k), int(w * k))