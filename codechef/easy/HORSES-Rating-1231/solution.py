t = int(input())
for _ in range(t):
    n = int(input())
    s = list(map(int, input().split()))
    # your code goes here
    s.sort()
    min_dif = s[1] - s[0]
    for i in range(1,len(s)-1):
        if(s[i+1] - s[i] < min_dif):
            min_dif = s[i+1] - s[i]
            
    print(min_dif)
