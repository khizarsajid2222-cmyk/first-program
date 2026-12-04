count=1
while count <= 100 :
   print('good by',count)
   count+=1
print(count)

i = 1
while i <= 5: 
    print(i)
    i += 1

i=100
while i>=1:
      print(i)            
      i-=1

# n=int(input('enter a table '))
# i=1
# while i<=10:
#     print(n*i)
#     i+=1

    #brake 
i = 1
while i <= 5: 
    print(i)
    if(i==3):
        break
    i += 1
# continue
i = 1
while i <= 5: 
    if(i==3):
        i+=1
        continue
    print(i)
    i += 1
    #odd
 
i = 1
while i <= 100: 
    if i % 2 == 0:
        i += 1
        continue
    print(i)
    i += 1
     
     #even
i = 1
while i <= 5: 
    if i % 2 != 0:
        i += 1
        continue
    print(i)
    i += 1
    # for use 
list=[1,2,3,4,5,6]
for ele in list:
    print(ele)
string=('my name','is khizar')
for chr in string :
    print(chr)
else:
    print('end')
# functin for loops range ()
seq=range(10)

for i in seq:
    print (i)

    seq=range(2,10)

for i in seq:
    print (i)

    seq=range(2,100,2)

for i in seq:
    print (i)
     #print a table of n
int(input("enter a value:"))
i=1
while i<=10:
    print(17*i)
    i+=1
print("table ended")
#another way
i=1
while i<=10:
    print("3 x",i,"=",3*i)
    i=i+1

