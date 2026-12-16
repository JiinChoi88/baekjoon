n = int(input())
n_list = list(str(n))

size = len(n_list)
new_list = []
for i in range(0,size,1):
    new_list.append(int(n_list[i]))

new_size = size//2
count = new_size
count2 = count + new_size
a = 0
b = 0
start = 0

while True:
    a = 0
    b = 0
    if size == 1:
        print(0)
        break
    
    for i in range(start,count,1):
        a += new_list[i]
    for k in range(count, count2 ,1):
        b += new_list[k]

    if a == b:
        print(new_size*2)
        break

    if start + new_size*2 == size:
        start = 0
        new_size -= 1
        a = 0
        b = 0
        count = new_size
        count2 = count+new_size
    else:
        start += 1
        count += 1
        count2 += 1