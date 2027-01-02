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
    