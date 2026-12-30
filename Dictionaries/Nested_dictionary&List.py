#Nested dictionary & List
 # dictionay_name = {key1:{dict},key2:value,key3:[list]}
name = {
    "ganshyam":{"roll_no":23,"course":"python"},
    "jagdish":{"roll_no":24,"course":"CPP"}
}
# Accessing of nested dictionary 
 # dictionary_name[key][subkey]
print(name["jagdish"]["course"]) 

# Adding the values in the dictionary
 #dictionary_name[key][sub_key]=value
name["ganshyam"]["phoneNo"]=998212
print(name["ganshyam"])

# Deleting of the nested dictionary [if you want to return the deleted value then use ["pop function"]]
 # del dictionary_name[key][subKey]
del name["ganshyam"]["phoneNo"]
print(name["ganshyam"])
#print(name["ganshyam"].pop("phoneNo"))

# Nesting a list in dictionary
travelData = {
    "gujrat":["somnath","statue of unity"],
    "Rajsthan":["jaipur"]
}
print(travelData)

#Dictionary within list
Marks = [{
    "Name":"Ram",
    "rollNo":23,
    "marks":23
},
{
    "Name":"Ganshayam",
    "rollNo":24,
    "marks":25,
    "phoneNo":[9234,1234]
}]
print(Marks)
print(Marks[0])
print(Marks[1])
print(Marks[1]["phoneNo"][1])


