arr = [int(input()) for _ in range(8)]

new_arr = []
number = []

for i in range(0,5,1):
    max_num = max(arr)
    index = arr.index(max_num)
    new_arr.append(max_num)
    number.append(index)
    arr[index] = 0
    
result = 0
for a in range(0,5,1):
    result += new_arr[a]



print(result)
for j in range(0,5,1):
    print(min(number)+1, end = ' ')
    number.remove(min(number))