# cook your dish here
n = int(input())
l = list()
for _ in range(n):
    a = int(input())
    l.append(a)

l = sorted(l)

for i in range(0,n):
    print(l[i])