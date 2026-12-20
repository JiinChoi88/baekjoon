n, m = map(int, input().split())

k = (min(n, m) - 1) // 2   # 통째로 벗길 수 있는 겹 수
w = n - 2 * k              # 남은 사각형의 가로
h = m - 2 * k              # 남은 사각형의 세로

if h == 1:                 # 가로 한 줄 → 오른쪽 끝
    print(k + w - 1, k)
elif w == 1:               # 세로 한 줄 → 위쪽 끝
    print(k, k + h - 1)
else:                      # 짧은 변이 2칸 → 출발점 바로 위
    print(k, k + 1)