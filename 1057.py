round, a, b = map(int,input().split())
count = 1
if a>b:
    t = a
    a = b
    b = t
    
while (a!=1) or (b!=2):
    
    if a+1 ==b and b%2==0:
        break

    if a%2 == 0:
        a//=2
    elif a==1:
        a = 1
    else:
        a = a//2+1

    
    if b == 2:
        b = 2
    elif b%2 == 0:
        b//=2
    else:
        b = b//2+1

    
    count+=1

print(count)
        
