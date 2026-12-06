n, m = map(int, input().split())
board = [input() for _ in range(n)]
count = 0

for i in range(0,n,1):
    for k in range(0,m,1):
        if board[i][k] == "-":
            if k == m - 1 or board[i][k + 1] != "-":
                count += 1


for i in range(0,m,1): #8
    for k in range(0,n,1): #7
        if board[k][i] == "|":
            if k == n - 1 or board[k+1][i] != "|":
                count += 1

print(count)