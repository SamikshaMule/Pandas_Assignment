import pandas as pd 
s=pd.Series([i for i in range(20)])
print(s[s%3==0])