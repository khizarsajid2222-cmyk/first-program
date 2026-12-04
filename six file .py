def calculate_sum (a,b):
       sum=a+b
       print(sum)
       return sum      

calculate_sum(2,5)
calculate_sum(1,5)
#function defination
def calculate_sum (a,b):# parameter
       return a+b
val=calculate_sum(1,0)#function call , argument
print(val)

def print_hello ():
    print("hello")
print_hello() 

def average_store(a,b,c):
      sum=a+b+c
      average=(sum)/3
      print(average)
average_store(2,3,4)

print("hello",end=" ")
print("my name")


#waf to print the length of a list.
city=["my name","your name"]
def print_city(list):
    print(len(list))
print(len(city))

#waf to print the element of list
list=['my name',"khizar",'ali']
def print_list(list):
    for item in list:
        print(item,end=" ")
print_list(list)
#recuring
def show(a):
    if(a==0):
        return
    print(a)
    show(a-1)
show(10)
#calucultae the sum of n 
def cal_sum(n):
     if(n==0):
          return 0
     return  cal_sum(n-1)+n
sum=cal_sum(5)
print(sum)