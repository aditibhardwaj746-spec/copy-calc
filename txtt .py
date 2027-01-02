print ("Hello World")

a=10
b=20
sum=a+b
print("Addition=",sum)
name= input("enter your name:")
print("hello",name)

num=int(input("enter a number:"))
if num  % 2==0:
    print("even number")
else:
    print("odd number")

a=20
b=30
if a>b:
    print("A is greater")
else:
    print("B is greater")
    

a=10
b=20
c=30
avg=(a+b+c)/3
print("Average=",avg)

num=5
for i in  range (1,11):
    print(num,"x",i,"=",num*i)


    num=5
    fact=1
    for i in range(1,num+1):
        fact = fact * 1
    print("Factorial=", fact )


num=int(input("enter a number:"))
if num > 0:
    print("positive number")
elif num < 0:
    print("Negative number")
else:
    print ("Zero")

