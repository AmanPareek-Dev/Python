# With print function
def add(a,b):
    c = a+b
    print(c)
add(4,5)
    

#With Return in function

def sum(a,b):
    c = a+b
    return c #It will not print anything because return statement gives nothing until we print it.
print(sum(3,7))

#Coding Exercise for title Case
def title(fname,lname):
    Fname = fname.title()
    Lname = lname.title()
    print(f"{Fname} {Lname}")
title("aman","pareek")

     