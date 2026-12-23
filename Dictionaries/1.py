# Dictionary
studentID = {
    1:"jagdish",
    2:"ram",
    3:"laakhan"
}
print(studentID)

# Accessing the dictionary
  # dictionary_name[key]

print(studentID[1])  

# Update on dictionary 
 # dictionary_name[key] = Updated Value

studentID[1]="kishan"
print(studentID)

# Updation of New key in the dictionary
 # dictionary_name[key] = value

studentID[4]="ramandeep"
print(studentID) 

# Nested Dictionary
 # dictionary_name[key] = {key:value,key:value}

studentID[2]={2.1:"joginder",2.2:"joginder Pareek"}
print(studentID) 

# Accessing of the dictionary
  # dictionay_name[key][sub_key_if_Have] OR dictionary_name.get(key)

print(studentID[2][2.2])
print(studentID.get(2))  

