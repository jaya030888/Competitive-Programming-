t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    # your code goes here
    
    a.sort()
    
    for i in range(k):
        a.pop(0)
        a.pop()
        
    res = 0
    for i in a:
        res+=i
        
    res = res / (n- 2*k)
    
    print(f"{res:.6f}")
        
    
    
