marks = {
    "abhishek" : 91,
    "harsh" : 98,
    "shubham" : 94,
    "aditya" : 90
}
print(marks) 
# key and value print

print(len(marks)) 
# length of dictionary 


print(marks.items())
# return a list of key values tuples

print(marks.keys())
# return a list containning dictionary keys 

marks.update({"aditya": 95})
#updates the dictionary with supplied key value pairs
print(marks)

print(marks.get("Shubham")) 

print(marks.values())
# return all values of dictionary 

marks.copy()   # create a shallow copy 
print(marks)

marks.setdefault("Course","BTech") # insert a key with default value if key not exist 
print(marks)

print(marks.fromkeys(marks,99))
#create a new dictionary using specified key and common values 

print(marks.popitem())# REMOVE AND RETURN LAST INSERTED KEY VALUE


print(marks.pop("aditya"))
#remove the elements with specified key 

marks.clear()
print(marks)
# remove all the elements from dictionary
