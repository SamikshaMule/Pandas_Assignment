import pandas as pd
s=pd.Series(50,index=[0,1,2,3,4])
print(s)

#Creating a series from a dictionary
d={'Name:':'Hardik','IPLteam:':'MI','Runs:':'1500'}
s=pd.Series(d)
print(s)