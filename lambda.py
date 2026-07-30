import pandas as pd
s=pd.Series(
    data=[1000,2000,3000,4500,6000],
        index=['sunny','bunny','chinny','vinny','pinny']      
)
print(s[lambda s:[ True if sal in range(2500,5001)else False for sal in s ]])