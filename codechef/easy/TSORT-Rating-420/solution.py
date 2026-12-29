# cook your dish here

def merge_sort(arr):
    n = len(arr)
    if(n <= 1):
        return arr
    mid = n//2
    left = merge_sort(arr[0:mid])
    right = merge_sort(arr[mid:])
    
    return(merge(left,right))
    
def merge(left,right):
    sorted_arr = []
    i = 0
    j = 0
    
    while (i<len(left) and j<len(right)):
        if(left[i] <= right[j]):
            sorted_arr.append(left[i])
            i+=1
        else:
            sorted_arr.append(right[j])
            j+=1
            
    sorted_arr.extend(left[i:])
    sorted_arr.extend(right[j:])
    
    return sorted_arr
    
    
n = int(input())
l = list()
for _ in range(n):
    a = int(input())
    l.append(a)

l = merge_sort(l)

for i in range(0,n):
    print(l[i])

