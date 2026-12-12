n = int(input())
num = 64
count = 0
box = []

if num == n:
    print(1)
elif num//2 == n:
    print(1)
else:
    while num!=0:
        num //= 2
        
        if num > n:
            continue
        else:
            if (len(box) >= 2) and (box[-1]==box[-2]):
                box.remove(box[-1])
            box.append(num)
            box.append(num)
        if (sum(box)>n)and(len(box)>=2):
            box.remove(box[-1])
            if (sum(box)>n)and(len(box)>=2):
                box.remove(box[-1])
    
        if sum(box) == n:
            break
    print(len(box))





    

