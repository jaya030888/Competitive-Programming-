# TSORT - Rating 420

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Simple Sorting

Given a list of numbers, you have to sort them in non decreasing order.

### Input Format
- The first line contains a single integer, $N$, denoting the number of integers in the list.
- The next $N$ lines contain a single integer each, denoting the elements of the list.
### Output Format

Output $N$ lines, containing one integer each, in non-decreasing order.

### Constraints
- $1 \leq N \leq 10^6$
- $0 \leq$ elements of the list $\leq 10^6$
### Sample 1:
Input
Output
```
5
5
3
6
7
1
```
```
1
3
5
6
7
```

## Solution

**Language:** Python  
**Runtime:** 4.53 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T18:40:12.407Z  

```py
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


```

---

[View on CodeChef](https://www.codechef.com/problems/TSORT)