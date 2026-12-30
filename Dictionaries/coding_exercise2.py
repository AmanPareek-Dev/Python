# Add new srudent in the nested dictionary with using the function 
def addNewStudent(name,age,rollNo,course):
    newEntry = {
        "name":name,
        "rollNo":rollNo,
        "age":age,
        "course":course
    }
    return newEntry

studentData = [
    {
        "name":"Ram",
        "rollNo":10,
        "age":28,
        "course":"Python"
    },
    {
        "name":"Mohun",
        "rollNo":20,
        "age":22,
        "course":"Java"
    },
    addNewStudent("Shyam",22,18,"C++")
    
]
print(studentData)
# def addNewStudent(name,age,rollNo,course):
#     newEntry = {
#         "name":name,
#         "age":age,
#         "rollNo":rollNo,
#         "course":course
#     }
#     print(newEntry)