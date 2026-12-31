# Global and Local variable

a = 10 #global variable
def display():
    a = 15 #local variable
    def show():
        print(a)
    show() # we can not call this outside of this display
display()  

a,b = 5,6
if a<b:
    c = a+b
print(c) # thier is no block scope in python   