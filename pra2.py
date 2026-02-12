# if and else logic , if, elif and else logic

# age = 18
#
# if age>= 18:
#     print ("eligible for voting")
# else:
#     print("not eligible")

# age1 = input("enter age of person:  ")
#
# if int(age1)>=18:
#     print( "eligible for voting ")
# else:
#     print(" not eligible for voting ")

# gender = input("enter gender of the person ")
# if gender in ('m','M','male','Male','MALE'):
#     print("ask to buy ticket")
# elif gender in ( 'f',"F",'FEMALE','female','Female'):
#     print("give free ticket in ksrtc ")
# else:
#     print("please enter correct credentials")

'''infor = print ( " enter the  gender and age ")
gender = input("enter gender: ")
age = int(input("enter age: "))
is_handicap = input("Is handicapped? (yes/no): ").lower() in ('yes','y','YES','Y')

if gender in ('f','F','female','FEMALE','Female') and (age >0):
    print("give ticket free because comes under ksrtc rule")
elif gender in ('m', 'male', 'Male', 'MALE') and (age > 0) and is_handicap:
    print("give reservation seat and discout 70% in his ticket")
elif gender in ('m','male','Male','MALE') and (age>=0 and age<= 5):
    print("boy under age and give free to travel")
elif gender in ('m','male','Male','MALE') and (age>5 and age<= 12):
    print("give half ticket")
elif gender in ('m','male','Male','MALE') and (age>12 and age<= 59):
    print("give full ticket and no discount")

elif gender in ('m','male','Male','MALE') and (age>59):
    print("give full ticket and mention discount of senior citizen")
else:
    print("welcome,please enter correct credentials and again visit") '''

# print ( " enter the  gender and age ")
# gender = input("enter gender: ").lower()
# age = int(input("enter age: "))
# is_handicap = input("Is handicapped? (yes/no): ").lower() == 'yes'
#
# if gender =='female' and (age >0):
#     print("give ticket free because comes under ksrtc rule")
# elif gender =='male' and (age > 0) and is_handicap:
#     print("give reservation seat and discout 70% in his ticket")
# elif gender =='male' and (age>=0 and age<= 5):
#     print("boy under age and give free to travel")
# elif gender =='male' and (age>5 and age<= 12):
#     print("give half ticket")
# elif gender =='male' and (age>12 and age<= 59):
#     print("give full ticket and no discount")
# elif gender =='male' and (age>59):
#     print("give full ticket and mention discount of senior citizen")
#
# else:
#     print("welcome,please enter correct credentials and again visit")

# WHILE LOOP

a = 10
b=2
print(a+b)
print(a-b)
print(a*b)
print(a/b) #5.0
print(a//b) #5
print(a**b)  #100

# swaping

x = 10
y = 5

temp =x
x = y
y = temp

print("value x: " + str(x) + " value of Y: " + str(y))
print("value of x after swaping is: ",format(x))
print("value of y after swaping is: ",format(y))

# boy_name = input("enter the boy name: ")
# boy_age = int(input ("enter the age of boy: "))
# girl_name = input("enter the girl name: ")
# girl_age = int(input("enter the age of girl: "))
#
# age_diff = abs(boy_age - girl_age)
# print(boy_name + " loves sincerely with "+ girl_name + " and there age difference is " + str(age_diff))
#
# print(f"{boy_name} loves sincerely with {girl_name} and there age difference is {age_diff}")

first_name = "suresh"
last_name = "laxmi"
full_name = first_name +" "+ last_name
print(full_name)

print(f"{first_name} {last_name}")

print(first_name*3)

message = "    I am nothing but after did this course I have all          "
print("origingal length: " ,len(message))
print("after stripe length ",len(message.strip()))
print(message.upper())
print(message.lower())
print(message.replace('I','we'))
print(message[4])
print(message[6])
print(message[2: 16: 1])
print(message[: : 6])

name = "Raju Hi"
print(name[0: ])
print(name[ :4])
print(name[2])
girl_age = 20
boy_age = 10
print(boy_age and girl_age > 5)
print(boy_age and girl_age < 11)


print(boy_age or girl_age > 5)
print(boy_age or girl_age < 11)

# list practice
items = ["suresh","a",12,12.34,[1,2,3],{1:'R',2:'T'},(1,23),{5,6,6}]
print(items)
print(len(items))
print(type(items[4]))
print(type(items[0]))
print(items)
print(items.pop())
print(len(items))
print(items)

print(items.pop(1))
print(items)
# print(items.remove('a'))
# print(items)
i = items.insert(1,"Ram")
print(items)










