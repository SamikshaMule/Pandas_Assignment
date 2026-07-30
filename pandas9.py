#slicing in sereies
import pandas as pd
import numpy as np
arr=np.array([10,18,15,22,77,55])
s=pd.Series(arr,index=['A','B','C','D','E','F'])
print(s)
print(s[1:5:2])
print(s[0:6:2])