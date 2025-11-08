print("Hello world")

name=input("your name")
print(name + " Welcome ")

#functions

def max_num(num1,num2,num3):
    if num1>=num2 and num1>=num3:
        return num1
    elif num2>=num1 and num2>=num3:
        return num2
    else:
        return num3
print(max_num(3,2,1))

def even_odd(num):
    if num%2==0:
        return str(num) + " is Even"
    else:
        return str(num) + " is Odd"
print(even_odd(3))

name="srishti"
print(name[::-1])
