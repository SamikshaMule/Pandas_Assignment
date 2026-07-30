#Select operation in data frame
import pandas as pd

empdata={'empid':[101,102,103,104,105,106],
         'ename':['Sachin','Vinod','Lakhbir','Anil','Devinder','UmaSelvi'],
         'Dob':['12-01-2012','15-01-2012','05-09-2007','17-01-2012','05-09-2007','16-01-2012']}

df=pd.DataFrame(empdata)
print(df)

print("------")
print(df.empid)
print("------")

print(df[['empid','ename']])
print("------")

#To add & rename a column in data frame
s=pd.Series([10,15,18,22])
df=pd.DataFrame(s)

df.columns=['list1']
df['list2']=20
df['list3']=df['list1']+df['list2']
print(df)

# To delete a column in data frame
del df['list3']
print(df)

df.pop('list2')
print(df)

#To delete a column using drop()
s=pd.Series([10,20,30,40])
df=pd.DataFrame(s)
df.columns=['list1']
df['list2']=40
df1=df.drop('list2',axis=1)
df2=df.drop(index=[2,3],axis=0)
print(df)
print("After deletion:")
print(df1)
print("After row deletion:")
print(df2)