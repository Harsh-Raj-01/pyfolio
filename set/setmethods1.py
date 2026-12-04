s = {1,2,3,4}

print(len(s))  # length of set

s.remove(3)  # remove the elements you want to remove from set
print(s)

s.discard(2)  #remove the elements without generating can error if elements not exist
print(s)

print(s.pop())  # remove the random elements from the set

s.clear()   #  empty the set s 
print(s)
