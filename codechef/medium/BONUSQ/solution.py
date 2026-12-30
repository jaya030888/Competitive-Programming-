# cook your dish here
t = int(input())
for _ in range(t):
    n,m,k = map(int, input().split())
    
    arr = []
    
    for i in range(n):
        s = input()
        arr.append(s)
        
    def add(s,m):
        if(m == -1):
            return 0
        return int(s[m]) + add(s,m-1)
    
    fail = []
    al_pas = 0
    
    for i in range(n):
        if(add(arr[i],m-1) >= k):
            al_pas+=1 
        elif(add(arr[i],m-1) == k-1):
            fail.append(arr[i])
    
    res = 0
    index = 0
    
    for i in range(m):
        x = 0
        for j in range(len(fail)):
            if(fail[j][i] == "0"):
                x+=1
        if(x>res):
            res = x
            index = i
            
    def add_index(s,m,index):
        if(m == -1):
            return 0
        if(m== index):
            return 1 + add_index(s,m-1,index)
        return int(s[m]) + add_index(s,m-1,index)
            
    pas = 0
    
    for i in range(len(fail)):
        if(add_index(fail[i],m-1,index) >= k):
            pas+=1
                
    
            
    print(al_pas + pas)
                
            
        