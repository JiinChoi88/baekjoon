n = int(input())
friend = [input() for _ in range(n)]

answer = 0
for i in range(n):
    count = 0
    for j in range(n):
        if i == j:
            continue
        # 직접 친구
        if friend[i][j] == 'Y':
            count += 1
            continue
        # 친구의 친구: i와 j 둘 다와 친구인 k가 있는지
        for k in range(n):
            if friend[i][k] == 'Y' and friend[k][j] == 'Y':
                count += 1
                break
    answer = max(answer, count)

print(answer)