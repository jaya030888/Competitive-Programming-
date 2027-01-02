# Create a DataFrame from List

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Write a solution to **create** a DataFrame from a 2D list called `student_data`. This 2D list contains the IDs and ages of some students.

The DataFrame should have two columns, `student_id` and `age`, and be in the same order as the original 2D list.

The result format is in the following example.

 

 **Example 1:** 

```
Input:
student_data:
[
  [1, 15],
  [2, 11],
  [3, 11],
  [4, 20]
]
Output:
+------------+-----+
| student_id | age |
+------------+-----+
| 1 | 15 |
| 2 | 11 |
| 3 | 11 |
| 4 | 20 |
+------------+-----+
Explanation:
A DataFrame was created on top of student_data, with two columns named student_id and age.

```

## Solution

**Language:** Python  
**Runtime:** 271 ms (beats 81.11%)  
**Memory:** 75.7 MB (beats 9.97%)  
**Submitted:** 2027-01-02T16:51:30.256Z  

```py
import pandas as pd

def createDataframe(student_data: List[List[int]]) -> pd.DataFrame:

    # n = len(student_data)

    # student_id = []
    # age = []
    # for i in range(n):
    #     student_id.append(student_data[i][0])
    #     age.append(student_data[i][1])

    # data = {
    #     "student_id" : student_id,
    #     "age" : age
    # }

    # return pd.DataFrame(data)

    return pd.DataFrame(student_data, columns = ["student_id", "age"])
    
```

---

[View on LeetCode](https://leetcode.com/problems/create-a-dataframe-from-list/)