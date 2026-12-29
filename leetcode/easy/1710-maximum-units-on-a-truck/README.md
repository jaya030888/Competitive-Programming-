# Maximum Units on a Truck

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are assigned to put some amount of boxes onto **one truck**. You are given a 2D array `boxTypes`, where `boxTypes[i] = [numberOfBoxesi, numberOfUnitsPerBoxi]`:

- `numberOfBoxesi` is the number of boxes of type `i`.
- `numberOfUnitsPerBoxi` is the number of units in each box of the type `i`.

You are also given an integer `truckSize`, which is the **maximum** number of **boxes** that can be put on the truck. You can choose any boxes to put on the truck as long as the number of boxes does not exceed `truckSize`.

Return *the **maximum** total number of **units** that can be put on the truck.* 

 

Original
Python3
 **Example 1:** 

```
Input: boxTypes = [[1,3],[2,2],[3,1]], truckSize = 4
Output: 8
Explanation: There are:
- 1 box of the first type that contains 3 units.
- 2 boxes of the second type that contain 2 units each.
- 3 boxes of the third type that contain 1 unit each.
You can take all the boxes of the first and second types, and one box of the third type.
The total number of units will be = (1 *3) + (2* 2) + (1 * 1) = 8.

```

 **Example 2:** 

```
Input: boxTypes = [[5,10],[2,5],[4,7],[3,9]], truckSize = 10
Output: 91

```

 

 **Constraints:** 

- `1 <= boxTypes.length <= 1000`
- `1 <= numberOfBoxesi, numberOfUnitsPerBoxi <= 1000`
- `1 <= truckSize <= 106`

## Solution

**Language:** Python  
**Runtime:** 34 ms (beats 9.87%)  
**Memory:** 19.7 MB (beats 5.73%)  
**Submitted:** 2026-12-29T20:07:48.677Z  

```py
class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:

        def merge_sort(arr):
            if(len(arr)<=1):
                return arr
            mid = len(arr) // 2
            left = merge_sort(arr[:mid])
            right = merge_sort(arr[mid:])

            return merge(left,right)

        def merge(left,right):
            i=0
            j=0
            sorted_arr = []

            while(i<len(left) and j<len(right)):
                if(left[i][1] >= right[j][1]):
                    sorted_arr.append(left[i])
                    i+=1
                else:
                    sorted_arr.append(right[j])
                    j+=1 

            sorted_arr.extend(left[i:])
            sorted_arr.extend(right[j:])

            return sorted_arr

        arr = merge_sort(boxTypes)
        res = 0

        for i in range(len(arr)):

            if(truckSize <= 0):
                return res

            x = min(arr[i][0], truckSize)
            res += x*arr[i][1]
            truckSize-=x

        return res

        
        
 
        
```

---

[View on LeetCode](https://leetcode.com/problems/maximum-units-on-a-truck/)