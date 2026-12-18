n = int(input())
arr = list(map(int,str(n)))
arr = sorted(arr,reverse=True)
size = len(arr)
for i in range(0,size,1):
    print(arr[i],end='')