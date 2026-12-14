import numpy as np
def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    res=[]
    b=np.array(b)
    if len(b)!=len(a[0]):
        return -1
    for i in a:
        i=np.array(i)
        res.append(i@b)
    return res