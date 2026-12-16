n = int(input())
book = []
count = [0]*n

for i in range(0,n,1):
    name = input()
    if name in book:
        name_index = book.index(name)
        count[name_index] += 1
    else:
        book.append(name)

number = 0
max_num = max(count)
number = count.count(max_num)

new_list = []
if number < 2:
    num_index = count.index(max_num)
    result = book[num_index]
    print(result)
else:
    for i in range(0,n,1):
        if count[i] == max_num:
            new_list.append(book[i])
    
    new_list = sorted(new_list)
    print(new_list[0])