# cook your dish here
t = int(input())
for _ in range(t):
    n,x = map(int, input().split())
    a = list(map(int, input().split()))
    
    def add(arr,n):
        if(n==-1):
            return 0
        return arr[n] + add(arr,n-1) 
        
        
    sum_arr = add(a, n-1)
    
    res = 0
    
    for i in a:
        if(sum_arr + i == x):
            if(res > 0):
                print("NO")
                res+=1
                break
            res+=1 
                
    if(res == 1):
        print("YES")
        