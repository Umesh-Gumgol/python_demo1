school = {"jack","hi","high","tolly"}
for items in school:
    print(items)
    # print(items)
print('&'*100)
school = ("jack","hi","high","tolly") #Tuple is immutable
for items in school:
    print(items)

cities = ["Bangaloe","Mysore","Hubblli","Dharwad"]#List is mutable

for index, city in enumerate(cities):
    print("index of cities are: ",index, "name of cities are: ", city)

i=1
while(i<=len(cities)):
    print("cities are: ",i*cities)
    i= i+1

Books = {"author":"title of book","Raja":"Harry poter","Martin":"Think high"}

for book_author,book_title in Books.items():
    print("name of author are: ",book_author,"  & " ,"book title: ", book_title)

for i in range(1,11):
    # print(f"2x{i}={2*i}")
    print( " 2 x ",i, "=", ( 2*i))

name = "Raju"

for index,letter in enumerate(name):
    print((index+1)*letter)
      # print(letter * (index+1))

for i in range(1,11):
    print(i)

for i in range(1,11):
    print(i,end=" ")

'''hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh'''

