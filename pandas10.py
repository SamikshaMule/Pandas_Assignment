#create Dataframe from series
import pandas as pd
s=pd.Series(['a','b','c','d'])
df=pd.DataFrame(s)
print(df)