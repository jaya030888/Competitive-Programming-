# cook your dish here
t = int(input())

for _ in range(t):
    n,m = map(int, input().split())
    a = input()
        
    
    if("1" not in a):
        print(n*m)
    else:
        if(m%2 != 0):
            x = a 
        else:
            x = a*2
        
        total = x.count("1")
        
        left = 0
        right = 0
        res = 0 
        
        for i in x:
            left += int(i)
            right = total - left
            if(left == right):
                res+=1
            
        print(res)
                
    