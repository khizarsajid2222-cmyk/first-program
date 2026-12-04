gen=(x*x for x in range (5))
for i in gen:
  print(i)

def add(a,b,c):
  return a+b+c
number=[1,2,3]
print(add(*number))

def person(name,ge):
  print(name,ge)
data={'name':'ali','ge':'23'}
person(**data)

a=[1,2,3]
b=[4,5]
result=[*a,*b]
print(result)
"""* → iterable (list, tuple, string) ko unpack karta hai.
** → dictionary ko unpack karta hai.
Function call mein arguments spread karne ke liye use hota hai.
List/tuple literals mein sequences ko merge karne ke liye use hota hai.

Simple rule:
 * = "items ko khol do"
 ** = "dictionary ke key-value pairs ko khol do" ✅"""
person=("khizar",23,('pakistan','haripur'))
name,age,(country,city)=person
print(name,age,(country,city))

person=lambda name,age: print(name,age)
nam={
    "name":'khizar',
    "age": 23
}
person(**nam)
name='khizar'

val_1=slice(0,3)
val_2=slice(3,6)
print(name[val_1])
print(name[val_2])