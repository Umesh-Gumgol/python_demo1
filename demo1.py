import pandas as pd
#
# print(dir(pd))
# d = {'col1':[1,2,3],'col2':["Raju","Maruthi","Ramesh"],'col3':[100,200,599]}
# df = pd.DataFrame(data=d)
# print(df)
#
# d1= [[1,2,3,4],["Jack","Hint","Ram","Parsuram"],[1500,2000,3000,4500]]
# print(d1)
# df1 = pd.DataFrame(data=d1,index=['id','name','salary'],columns=['A','B','C','D'])
# print(df1)

def greeting (name):
    print(f"{name},Good Morning")
greeting ("Raju")

def greeting(name,time):
    if 0<time<12:
        print(f"{name},good morning")
    elif 0<time<18:
        print(f"{name},good evening")
    elif 18<time<24:
        print(f"{name},good night")
greeting("Raju", 14)

def greeting_parameter(name,time):
    if time<0 or time >24:
        print("enter valid time")
    elif 0<=time<=12:
        print(f"{name},good morning")
    elif 12< time < 18:
        print(f"{name},good evening")
    elif 18<time<24:
        print(f"{name},good night")
greeting_parameter("Raju",0)

def count_check(source_count,target_count):
    if source_count<0 or target_count<0:
        print("enter correct values")
    elif source_count==target_count:
        print("both records match")
    else:
        print("both records not match")
count_check(11,1)

