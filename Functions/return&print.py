# for print (It does not return any value so we can not print the function)
def func1(a,b):
    c = a+b
    print(c)
func1(2,3)    

# for return (it return value for thr function which can be used as an Argument for another function)
def func2(a,b):
    c=a+b
    return c

def func3(x):
    return x+1


print(func2(2,3))
print(func3(func2(2,3))) # Passing return values as an argument for another function