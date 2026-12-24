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

# Deletinng of the dictionary
 #del dictionary_name[key] OR dictionary_namr.pop(key)

#studentID.pop(3)
#print(studentID)

 #To delete last one item we use pop iteam
#studentID.popitem()  
#print(studentID)

 # To clear all the iteam
#studentID.clear() 

#To print keys,values and items
print(studentID.keys())
print(studentID.values())
print(studentID.items()) # It will give key and value pair

#Loop in the dictionary
for i in studentID:
    print(i) #It will only the give the keys

for i in studentID.items():
    print(i) #It will give key and value pair

for i in studentID:
    print(studentID[i])# IT will give the values in the dictionary

# TO calculate length and copy a dictionary into another dictionary
print(len(studentID))    
studentID2 =studentID.copy()
print(studentID2)
