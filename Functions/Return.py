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

# Multiple return statement in above code
def title_multiple(F_name,L_name):
    if F_name == "" and L_name == "":
        return "You have not given names"
    else:
        formatedFrontName = F_name.title()
        formatedBackName = L_name.title()
        return formatedFrontName,formatedBackName # when there are more values for a single return statement it will print in Tuple
print(title_multiple("",""))  
print(title_multiple("aman","pareek"))  

