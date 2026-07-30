#selection in series using loc index label:
import pandas as pd
import numpy as np
arr=np.array([10,14,18,22,68,77,55])
s=pd.Series(arr)
print(s)
print(s.loc[:2])
print(s.loc[3:4])
s.loc[2:3]
print(s)

#selection using[]
arr=np.array([10,15,18,22,55,77])
s=pd.Series(arr)
print(s)
print(s[1])
print('\n')
print(s[3:4])
s[:3]