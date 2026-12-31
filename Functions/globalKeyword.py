# global keyword

def display():
    a = 20
    def show():
        global a
        a = 30
    print(f"value of 'a' before calling show function {a}") #20
    show()
    print(f"value of 'a' after calling show function {a}") #20[Because for global a it will search outside of every function but thier is no global variable so it will print same as inner]
display() 
print(a) # if thier is no global variale then global keyword can convert the local variable into global variable 