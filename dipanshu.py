'''name ="dipanshu"
age = 20
print("my age is :",age)
print("my name is :",name)

print(type(name))
print(type(age))
print(type(10.5))

age = 25
old = False
a = None
print(type(old))
print(type(a))'''

'''add
a = 10
b = 20
sum = a+b
print(sum)

substraction 
a =5000
b =1000
diff = a-b
print(diff)

division
A,B = 10,20
c = A/B
print(c)

multiplication
A,B = 10,20
c = A*B
print(c)

integral division
A,B = 1.5 ,3
c =A//B
print(c,A/B)

 floar float division
A,B = 12,5
C = A//B
print(C)

A,B = -12,5
c = A//B
print(c)

A,B = 12,-5
c = A//B
print(c)

'''

'''#sting input
name =input("name :")
print("your name :",name)

#int input
age =int(input("age :"))
print("your age :",age)

#float input
price = float(input("price :"))
print("your product price :",price)
'''
'''name =input("enter yor name :")
int =input("enter your age :")

print("my name is ",name ,"and i am ",int,"year old")'''

#vote system 
'''rint("hello sir wellcome :")
age = int (input("age :"))
if (age >=18):
    print("you eligible for vote :")
elif(age <18):
    print("you are not eligible for vote :")
else:
    print("invalid vote :")'''

#traffic light system
'''light = input("light :")
if (light == "stop"):
    print("stop :")
elif(light == "green"):
    print("go :")
elif(light == "blue"):
    print("wait :")
else:
    print("invalid light :thanks for follow traffic rules :")
'''

#if else one line 
'''food = input("food :")
eat ="yes" if food == "cake " else "no"
print("eat :")
'''
'''food = input("food :")
print("sweet")if food =="cake" or food == "jalebi" else print("not food :")
'''
#sallary txt calculator 
'''print("______sallary txt calculator________")
salary = float(input("enter your monthly salary ;"))

 #txt calculation

if (salary <= 25000):
    txt = salary * 0.05
elif (salary <= 50000):
    txt = salary * 0.10
else:
    txt = salary * 0.15

finel_salary = salary -txt
print("your monthely salary is :",salary)
print("your txt is :",txt)
print("your finel salary is :",finel_salary)
print("======thanks =======")'''

'''a = 50
b = 100
print("not false")
print(not(a>b))

val1 =False
val2 =True

print("AND operator :",val1 and val2)
print("OR oprator :",(a==b)or(a>b))
'''

"""a,b=1,2.0
sum = a+b
print("sum :",sum)"""

#typr conversion
''' =float("4")
b =4.25
print(type(a))
print(a+b)

name = input("enter your name :")
print("your name is :",name)'''

'''irst = int(input("enter 1st num :"))
second = int(input("enter 2nd num :"))
print("sum=",first+second)'''

'''a = float(input("enter fist :"))
b = float(input("enter second :"))
print("avg =",(a+b)/2)'''

'''a=int(input("enter first num :"))
b=int(input("enter second num :"))
print(a>=b)'''

#string
'''string1 ="this is string"
string2 ='this is 2 string'
string3 ="""this is 3 string"""
print(string1+"\n"+ string2 +"\n"+ string3)'''
#print(string1)
#print(len(string1))

#a="apna college"
#print(a[7])

'''str = "apna college"
print(str[:3])
print(str[5:])
print(str[-3:-1])

str = "i am studing python form apna college"
print(str.endswith("ege"))'''

#str = "i am studding python"
#str = str.capitalize()
#print(str.replace("o","a"))
#print(str)
#print(str.find("p"))
#print(str.count("i"))

'''age = int(input("age :"))
#nesting
if(age>=18):
    if(age>=80):
        print("cannot drive")
    else:
        print("can drive ")
else:
    print("can not drive")'''

'''marks = [97.0,87.9,85.5,92.8]
print(marks)
print(type(marks))
print(len(marks))
print(marks[1])
print(marks[2])

marks = ["dipanshu",95.5,97,"delhi"]
print(marks[1:4])'''

#assending order
#list = ["apple","banana","mango"]
#list.append(4)
#print(list.sort)
#print(list)

#desending order 
#list = ["apple","banana","mango"]
#list.append(4)
#print(list.sort(reverse=True))
#print(list)

'''list = ["apple","banana","mango"]
list.reverse()
print(list)

list = [2,1,3]
list.pop(1)
print(list)'''

#tuple
'''tup = ("dipanshu")
print(tup[0])
print(tup[3])
print(type(tup))
print(tup)'''
#tup = (5,6,8,9)
#print(tup.index(5))
#print(type(tup))
#tup = (5,6,8,9,6,5)
#print(tup.count(8))

#palindrome
'''list1 = [1,2,1]
copy_list1 = list1.copy()
copy_list1.reverse()
if (copy_list1 == list1):
    print("palindrome")
else:
    print("not palindrome")'''

'''info = {
    "name" : "dipanshu",
    "subject" : ["c","python"],
}
print(info)'''

#nested
'''student = {
    "name" : "dipanshu",
    "subject" : {
        "csa" : 85,
        "pst" : 82,
        "math" : 85,
        "hst" : 80,
        "bio" : 85,
    }
}
print(student["subject"]["pst"])'''

#empty set
'''collection = set()
print(type(collection))

set1 = {1,2,3,4}
set2 = {4,5,6,7}
print(set1.union(set2))
print((set1.intersection(set2)))'''

'''count = 1
while count <= 5:
    print("true")
    count += 1
i = 1
while (i <=5 ):
    print("dipanshu")
    i += 1'''
'''i = 1
while(i <=100):
    print(i , end=",")
    i +=1
print("loop end")    
'''
'''num = [1,4,9,16,25,36,49,64,81,100]
idx = 0
while idx<len(num):
    print(num[idx])
    idx += 1'''

'''num = (1,4,9,16,25,36,49,64,81,100)
x = 36
i = 0
while i <len(num):
    if (num[i]==36):
        print("found at idx",i)
        break
    else:
        print("finding..")
        i += 1'''

'''i =0
while(i<=5):
    if (i==3):
        i+=1
        continue
    print(i)
    i += 1'''

#loop for
'''nums = [1,2,3,4,5]
for val in nums:
    print(val)

str = "dipanshu"
for char in str:
    print(char)
else:
    print("end")
    '''

#found single char (for loop)
'''str = "dipanshu"
for char in str :
    if (char == 'a'):
        print("a found")
        break
    print(char)
    print("end")'''

'''def calc_sum(a,b):
    sum = a+b
    print(sum)
    return sum
calc_sum(5,10)
calc_sum(4,5)

def print_hello():
    print("hello")
print_hello()
print_hello()
print_hello()'''

'''def cal_prod(b,a=2):
    print(a*b)
    return a*b
cal_prod(1)'''

'''cities = ["delhi", "gurgaon", "nodia", "pune", "mumbai", "chennai"]

def print_len(cities):
    for city in cities:
        print(len(city))

print_len(cities)
'''
'''cities =["mumbai","noida"]
print(cities[0])
def print_len(list):
    print(list)
'''
#factorial;
'''n=5
fact =1
for i in range (1,n+1):
    fact*=i
    print(fact)'''

#using function 
'''def cal_fact(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    print(fact)

cal_fact(5)'''

#recursion
'''def show(n):
    if n == 0:
        return 1

    print(n)
    show(n-1)
    print("end")
show(3)'''

'''def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fact(n-1)
print(fact(5))'''

#abstraction
'''from abc import ABC, abstractmethod

class Car(ABC):
    @abstractmethod
    def start(self):
        pass

class BMW(Car):
    def start(self):
        print("Car is starting")

c = BMW()
c.start()'''

#Encapsulation
'''class Student:
    def __init__(self, marks):
        self.__marks = marks

    def show(self):
        print("Marks:", self.__marks)

s = Student(85)
s.show()'''

#inheratance
'''class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

d = Dog()
d.eat()
d.bark()'''

#Polymorphism
'''class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

d = Dog()
c = Cat()

d.sound()
c.sound()'''

