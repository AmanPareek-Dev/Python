marks = {
    "rahul":44,
    "shyam":78,
    "joinder":98
}
for i in marks.values():
    if i >= 90:
        print("A+")
    elif 89 > i >= 80:
        print("A")    
    elif 79 > i >= 70:
        print("B+")
    elif 69 > i >= 60:
        print("B")
    elif 59 > i >= 50:
        print("C")
    elif 49 > i >= 40:
        print("D")                   
    else:
        print("F")
        