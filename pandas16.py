import pandas as pd
s=pd.Series([10,20,30,40,50])
print("The no is greater than 25:\n",s[s>25])

s=pd.Series([i for i in range(20)])
print(s[s%3==0])
print("------------")

s=pd.Series([i for i in range(20)])
def odd_selection(s):
    return[True if i%2==0 else False for i in range(s.size)]
print(s[odd_selection])
print("-----------")