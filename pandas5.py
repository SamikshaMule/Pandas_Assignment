#head() 
import pandas as pd
import numpy as np
arr=np.array([10,15,18,22,55,77,42,48,97])
s=pd.Series(arr)
print(s.head())
print(s.head(3))
print("------------------")

#tail()
import pandas as pd
import numpy as np
arr=np.array([10,15,18,22,55,77,42,48,97])
s=pd.Series(arr)
print(s.tail())
print(s.tail(4))
print("--------------")

#head() and tail() method
empdata={'Dob':['12-01-2012','15-01-2012','05-09-2007','17-01-2012','05-09-2007','16-01-2012'],
         'empid':[101,102,103,104,105,106],
         'ename':['Sachin','Vinod','Lakhbir','Anil','Devinder','UmaSelvi']}
df=pd.DataFrame(empdata)
print(df)
print(df.head())
print(df.tail())
print("---------------")

df=pd.DataFrame(empdata)
print(df)
print(df.head(2))
print(df.tail(2))
print(df[2:5])

