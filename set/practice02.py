s = set()
s.add(20)
s.add(20.0)    
s.add("20")

print(len(s))

# when comparing integer = 20 and floating point number = 20.0
# python evulates their values and determine if they are numerical equal
# Hence 20 == 20.0 evulates as true 
