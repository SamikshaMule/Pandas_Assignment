import pandas as pd
runs={'TCS':{'Qtr1':2500,'Qtr2':2000,'Qtr3':3000,'Qtr4':2000},
      'WIPRO':{'Qtr1':2800,'Qtr2':2400,'Qtr3':3600,'Qtr4':2400},
      'L&T':{'Qtr1':2100,'Qtr2':5700,'Qtr3':35000,'Qtr4':2100}}
df=pd.DataFrame(runs)
print(df)
print(df.loc['Qtr3',:])
print(df.loc['Qtr1':'Qtr3',:])
print("-------------------")

#ex:2
runs={'TCS':{'Qtr1':2500,'Qtr2':2000,'Qtr3':3000,'Qtr4':2000},
      'WIPRO':{'Qtr1':2800,'Qtr2':2400,'Qtr3':3600,'Qtr4':2400},
      'L&T':{'Qtr1':2100,'Qtr2':5700,'Qtr3':35000,'Qtr4':2100}}
df=pd.DataFrame(runs)
print(df)
print(df.loc[:,'TCS'])
print(df.loc[:,'TCS':'WIPRO'])

empdata={'empid':[101,102,103,104,105,106],
         'ename':['Sachin','Vinod','Lakhbir','Anil','Devinder','UmaSelvi'],
         'Dob':['12-01-2012','15-01-2012','05-09-2007','17-01-2012','05-09-2007','16-01-2012']}

df=pd.DataFrame(empdata)
print(df)
print(df.loc[0])
df.loc[0:2]

runs={'TCS':{'Qtr1':2500,'Qtr2':2000,'Qtr3':3000,'Qtr4':2000},
      'WIPRO':{'Qtr1':2800,'Qtr2':2400,'Qtr3':3600,'Qtr4':2400},
      'L&T':{'Qtr1':2100,'Qtr2':5700,'Qtr3':35000,'Qtr4':2100}}
df=pd.DataFrame(runs)
print(df)
print(df.iloc[0:2,1:2])
print(df.iloc[:,0:2])

#Boolean indexing in data frame
dic={'Name':['Sachin Bhardwaj','Vinod Verma','Rajesh Mishra'],
     'Age':[37,35,40]}
df=pd.DataFrame(dic,index=[True,False,True])
print(df)
print(df.loc[True])
print()
print(df.iloc[1])