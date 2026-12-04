string1=("my name iis khizar ali sajid . and what is uyour naee ")
print(string1)
string2=("my name iis khizar ali sajid .\n and what is uyour naee ")
print(string2)
string3=("my name iis khizar ali sajid .\t and what is uyour naee ")
print(string3)
string1=("apna collage")
string2=("pakistan")
print(string1+string2)
#indexing
str=("khizar ali ")
print(str[3])
print(str[6])
#slicing as ma end sa 1 difit count nahi horta ha 
string=("coloruful")
print(string[0:8])
print(string[:10])
print(string[5:])
#negative slicing
string=('pakistan')
print(string[-8:-1])
# string function 
string=("apna collage")
print(string.endswith('age'))
#2nd function
string=("my name is khizar ali sajid ")
print(string.capitalize())# only  one time 
string=string.capitalize()#for ever
print(string)
#replace3nd function
string=("my school is good")
print(string. replace('my','you'))
# 4 funcrtion find string
string=('hooo hoo hoo and ')
print(string.find('n'))
#5funcction coune function 
str= ("from the school and collages from  ")
print(str.count('from'))
# write a program to input user first name print its length 
a=input("enter my name  ")
print("length of my name is  :",len(a))
# WAP to fiNd  Accouranse of $in a string
string=("hello ,i am a $ and price of $ is 99.5")
print(string.count('$'))
#conditional statement
age=65
if(age>=18):
        print("apply for lencence")
        print("apply for resolver")
light='pink'
if(light=='red'):
    print("stop")
elif(light=='green'):
      print("go")
elif (light =='yellow'):
      print('look') 
else:
  print("the lighr is broken ")
marks=78
if(marks>=90):
     grade ='A'
elif(marks>=80 and marks<90):
     grade = 'B'
elif(marks>=70 and marks >=80):
    grade='C'
else:
     grade='D'
print("grade of student=",grade)
age=65
if(age>=18):
    if(age>=80):
        print("cannot qualify")
    else:
     print("can derive")
else:
     print("cannot derive")    
     #wap TO CHECK IF A NUMBER INTERED BY  USER OS ODD OR ENEN
num=0
if(num==0):
     print('Even')
else:
     print('odd')
     #WAP to find a greater number of 3 enter  by the use 
a=int(input("enter first number"))
b=int(input('enter secound number'))
c=int(input('enter third number'))
if(a>=b and a>=c):
    print("larger number is :",a)
elif(b>=c and b>=c):
     print("larger number is :",b)
elif((c>=a and c>=b)):
     print("third is largst number:", c)
     #WAP to check if a number is multiple of 7 or not
     a=23
if(a % 7== 0):
     print("multiple of 7 :")
else:
     print('multiple of 7 is not')

     num = int(input("Enter a number: "))
#Write a Python program that asks the user to enter a number.

#If the number is positive, print "This is a positive number".

#If the number is negative, print "This is a negative number".

#If the number is zero, print "This is zero".
if num > 0:
    print("This is a positive number")
elif num < 0:
    print("This is a negative number")
else:
    print("This is zero")
"""Write a Python program that asks the user to enter a number.

If the number is even, print "The number is even".

If the number is odd, print "The number is odd".

If the number is zero, print "The number is zero"""
a = int(input("Enter a number: "))

if a == 0:
    print("The number is zero")
elif a % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")















