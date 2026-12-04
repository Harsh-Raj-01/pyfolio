s1 = { 1,2,3,4}
s2 = {4,2,5,6}

print(s1.union(s2)) 

print(s1.intersection(s2))

s=s1-s2
print(s)

e=s2-s1
print(e)

print(s1.symmetric_difference(s2))  #return elements that are not common in both sets 

print(s1.issubset(s2))

print(s1.issuperset(s2))
