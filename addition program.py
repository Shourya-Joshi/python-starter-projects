import math
print("hey! welcome to this simple addition program")
num=[]
counter=1
while True:
    if counter<3:
        number=input("type your {} number:".format(counter))
    else:
        number=input("type your {} number or type stop for sum of the numbers entered before".format(counter))
    if counter>=3 and number=="stop":
        break
    number=float(number)
    num.append(number)
    counter=counter+1
x=sum(num)
print("the sum of the given numbers=",x)


    
    
