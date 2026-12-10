import numpy as np
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    na=np.array(a)
    nb=np.array(b)
    # return np.sum(np.power(np.subtract(na,nb),1/n))
    return np.power(np.sum((nb-na)**2),1/2)
