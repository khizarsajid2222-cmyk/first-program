marks=[23,45.5,34]
print("marks", marks)
print(type(marks))
print(marks[0])
print(marks[2])
print(len(marks))
student=['khizar age is 23','uzair agge is 4s4']
print(student)
"""str=('khozao')
print(str[0])
str[0]="y"
print(str[0]) not valid"""
student=['kjidh', 23,3434]
print(student[1])
student[1]=24
print(student)
list=[1,3,2]
list.append(4)
list.sort(reverse=True)
list.reverse()
print(list)
list=[1,2,3]
list.insert(0,5)
list.pop(2)
print(list)
tuple=(1,1,3,4,)#augar single value ka bad kaoma nahi dala to python asa tuple nahi sumha gi 
print(tuple[0])
#function of tuple 
#find 
print(tuple.index(3))
#count
print(tuple.count(1))
#wap a program  ro ask the user to enter name of there three favorite movies and store them in a list
a=input("first move name")
b=input("secound move name move name")
c=input("third move name")
list=[a,b,c]
print(list)
#anoter way to write
movie=[]
a=input("first move name")
b=input("secound move name move name")
c=input("third move name")
list.append(a)
list.append(b)
list.append(c)
print(list)
#wap to check if a lisst contain a palin)drome of element( hint use copy ())
list1=[1,2,3,]
namelist1=list.copy()
namelist1.reverse()
if(namelist1==list1):
    print(" the list is palindrome ")
else:
    print("not a palindrome")
   # wap to count a number  of student with the grade 'A'in the following touple
grade=('A','B','C','A','A','D')
print(grade.count('A'))
#stor the above value in a list and sort then fron "A"to "D"
alphabat=['A','B','C','A','A','D']
alphabat.sort()
print(alphabat)

