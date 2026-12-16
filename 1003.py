n = int(input())
box = [int(input()) for _ in range(n)]

zero = [0]* 41
one = [0]*41

zero[0] = 1
zero[1] = 0

one[0] = 0
one[1] = 1

for N in range(2,41,1):
    zero[N] = zero[N-1] + zero[N-2]
    one[N]  = one[N-1]  + one[N-2]

for i in range(0,n,1):
    print(zero[box[i]], one[box[i]])