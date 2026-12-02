languages = ["PYTHON","JAVA",5,90.456,False,"C++"]
print(languages)
languages.append("SQL QUERY")
print(languages)

l1 = [3,10,5,7,8]

l1.sort(reverse = True )   #sort this list in desending order
print(l1)

l1.append(12)
print(l1)   # add number at end 

l1.sort()
print(l1)    #sort the list in ascending order

l1.reverse()   #reverse the list 
print(l1) 
 
l1.insert(4,6)   #insert the value where 4 is index and 6 is value to be inserted
print(l1)

l1.pop(0)   #value you want to pop at which index ?
print(l1)

l1.remove(6)  #remove the value from the list 
print(l1)

print(l1.count(8)) # count the digit occurance

print(l1.copy()) # create a shallow copy 

print(l1.index(5))  #know the position of the elements 

l1.clear()  #remove all the elements 
print(l1)
