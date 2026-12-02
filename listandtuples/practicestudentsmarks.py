marks = []
f1 = int(input("ENTER THE MARKS = "))
marks.append(f1)
f2 = int(input("ENTER THE MARKS = "))
marks.append(f2)
f3 = int(input("ENTER THE MARKS = "))
marks.append(f3)
f4 = int(input("ENTER THE MARKS = "))
marks.append(f4)

marks.sort()   # SORT THE MARKS 
print(marks)

e = sum(marks)  # Total Sum 
print(e)          

a = marks.count(40)  # Count the Number 
print(a)
