dict={
     'name' : 'khizar',
    "marks of student" : [23,55,66,77],
    'players': (1,3,4)
}
print(len(dict))
dict['name']='uzair'
dict["surname"]="sajid"# cresate newe stering
print(dict)

nulldict={}
nulldict['name2']='urwa'
print(nulldict)
#nested distuneary
dict={
'name':"khizar ali",
"subject":{
        "physic": 23.4,
        "math":55,
 }
    }
print(dict)
print(dict['subject']["math"])
#method of dict\
dict={
     'name' : 'khizar',
    "marks of student" : [23,55,66,77],
    'players': (1,3,4)
}
print(list(dict.keys()))#1
print(list(dict.values()))#2
print(list(dict.items()))#3
a=(list(dict.items()))
print(a[0])
print(dict.get('name'))#4
print(dict['name'])
dict.update({'city':'haripour'})
print(dict)
#sets are immutable or as ma word unique hota ha mutlab 2 ko do bar lucko to output ma 1 bar aye ga
val={1,3,4,'hello' ,3,6}
print(val)
# augar empty set write karna ho to 
collection =set()
print (collection)
#method of sets
collection = set()
collection.add(1)
collection.add(2)
#secound function 
collection.remove(2)
print(collection)
# 3rd method
collection.clear()
print(collection)
#4 function 
collection={2,3}
collection.pop()
print(collection)
#5 union function
val={1,2,3}
val2={2,3,4}
print(val.union(val2))
#6functionintersection
print(val.intersection(val2))
# Store a folloing word meanig in a pyton distionary
#table:'a piece of mango', 'list of fact and figures'
#car:' a small animals
dict={
   'table':list['a piece of mango', "list of fact and figures"],
    'car':'a small animals'
}
print(dict)
# you are given a list of a subject for a student . Assueme one class room is required for 1 subject. How many classrooms are needed by all s
student={'python','java','python','c++','C++'}
print(len(student))
a=input('mark of first student')
b=input('mark of secound student')
c=input('mark of third student')
marks={}
marks["Physics"] = a
marks["Biology"] = b
marks["English"] = c
print(marks)