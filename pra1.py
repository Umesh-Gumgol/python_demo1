# capitalize()  endswith() startswith() isalnum()
# casefold()    isalpha() isdecimal() isidentifier()
# lower()       isprintable()  isspace()
# islower()     count() len() stripe() split() split(sep=' ', maxsplit= )
# isupper()     d= '  '. join(  )
# swapcase()     slicing: s[1:4:1]
# title()

#
# name =  '''Good Mornig,"Hi I am citizen of 'India',I have right to vote in election".'''
# print (name)
#
# print(name.upper())
# print(name.lower())
# print(name.capitalize())
# print(name.casefold())
# print(name.islower())
# print(name.isupper())
# print(name.isprintable())
# print(name.isspace())


str = "   Raju, GOOD morning "
print(str.split(','))
print(len(str))
s = str.strip()
print(len(str.strip()))
print(len(s))
print(str.count('O'))
print(len(str[0:8:1]))

l1 = ["Raju","Ramesh",56.56,7,[1,3,5],(6,5,4),{65,56,5}]


la = l1.extend({3:"key1",4:"key2"})
print(l1)
print(type(l1[0]))
print(type(l1[1]))
print(type(l1[2]))
print(type(l1[3]))
print(type(l1[4]))
print(type(l1[5]))
print(type(l1[6]))
print(type(l1[7]))




d = {1:'Ram',2:'Sita','table':'emp'}
print(d)
# d1 = {1:'Ram',2:'Sita','table':'emp'}
# print(d1)

# print(id(d))
# print(id(d1))
#
# t = (1,2,3)
# t1 = (1,2,3)
#
# print(t)
# print(t1)
#
# print(id(t))
# print(id(t1))

# print(d.get('table'))
# print(d[1])
# print(d['table'])
# print(d.keys())
# print(d.values())
# print(d.items())
#
# d = {1:'Ram',2:'Sita','table':'emp'}
# print(d)
# d1=d.update({1:'Sri Ram'})
# print(d)
# d1 = d.update({2:'Rani Sita',4:'jack',6:'you'})
# print(d)
# d.pop('table')
# print(d)
# d.popitem()
# print(d)
#
# a = 2
# b = 'Sss academy'
# print(a*' '*b)


