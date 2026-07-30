#iteration on rows and columns
# iterrows()
import pandas as pd
l=[{'Name':'Sachin','SirName':'Bhardwa'},
{'Name':'Vinod','SirName':'Verma'}]
df1=pd.DataFrame(l)
print(df1)
for (row_index,row_value) in df1.iterrows():
    print('\n Row index is::',row_index)
    print('Row Value is::',row_value)

#iteritems
l=[{'Name':'Sachin','SirName':'Bhardwa'},
   {'Name':'Vinod','SirName':'Verma'}]
df1=pd.DataFrame(l)
print(df1)
for(col_name,col_value) in df1.iteritems():
    print('\n')
    print('Column Nmae is:',col_name)
    print('Column Values are:',col_value)