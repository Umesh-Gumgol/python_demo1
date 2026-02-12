# name = "I am Hero in this world"
# print(name.split())
# name1 = "I am Hero, in this world"
# print(name1.split(','))
# school = ['vmhs',2,4.5,2+3j,True,[4,5],(3,9)]
# var = "2//4/t8"
# print(var.isprintable())
# print(school)
# print(school[0])
# print(school[4])
# print(school[6])
# school.append('yes')
# print(school)
#
# school.clear()
# print(school)
#
# store = "basavaraj is here and he is walking"
# store1 = "Basavaraj is here, and, he is walking"
# print(store.count('a'))
# print(store.count('is'))
# print(store.split())
# print(store1.split(','))
# print(store.upper())
# print(store.isspace())
#
# boy_name = input("enter boy name : ")
# girl_name = input("enter girl name: ")
# boy_age =int(input("enter age of boy : "))
# girl_age = int(input("enter age of girl : "))
# boy_age_diff = abs(boy_age-girl_age)
#
# print(boy_name + " helps to " + girl_name + " and age is " + str(boy_age_diff))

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
