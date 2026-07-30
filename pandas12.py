#dataframe from list of dictionaries
import pandas as pd
l=[{'Name':'Sachin','SirName':'Bhardwa'},
{'Name':'Vinod','SirName':'Verma'},
{'Name':'Rajesh','SirName':'Mishra'}]
def1=pd.DataFrame(l)
print(def1)