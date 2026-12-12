n = int(input())
arr = [input() for _ in range(n)]

count = 0
while arr:
    string_arr = list(arr.pop(0))   # 지우면서 리스트에 넣기
    count += 1                      

    for k in range(len(string_arr)):
        word = ''.join(string_arr)
        while word in arr:          
            arr.remove(word)

        now = string_arr.pop(0)     # 지우면서 회전
        string_arr.append(now)

print(count)