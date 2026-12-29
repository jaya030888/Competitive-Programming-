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

        
        
 
        