# Activity 1 - tuple basics

fruits = ("apple", "banana", "cherry", "mango", "banana")
# 1.Determine the length of the fruits tuple.
print(len(fruits))

# 2.Identify the index of the initial occurrence of "banana".
print(fruits.index("banana"))

# 3.Attempt to modify "cherry" to "grape" within the tuple. Explain the outcome and the reason behind it.
fruits[2]="grape"
print(fruits)

# this error comes'tuple' object does not support item assignment because tuple is immutable

# 4.Transform the tuple into a list, make a modification, and then convert it back to a tuple.
x = list(fruits)
x[2] = "grape"
x = tuple(x)
print(x)

# Activity 2 -  Tuples Grouping
colors = ("red", "green", "blue")
shapes = ("circle", "square", "triangle")

# 1.Combine colors and shapes to create a new tuple called art.
art = colors + shapes
print(art)

# 2.Demonstrate how to repeat a tuple, specifically colors three times.
print(colors*3)

# 3.Add an art element called “Diamond” to the art tuple.
y=list(art)
y.append("Diamond")
y = tuple(y)
print(y)

# 4. Extract and print the middle element from the art tuple using slicing.
mid_ind = len(art) // 2
mid_len = art[mid_ind]
print(mid_len)

# 5 Verify if the string "square" exists within the art tuple.
if "square" in art:
    print("square is exist")
else:
    print("square is not exist")

# Activity 3: Tuple Operations
# Given the following list of student marks:

marks = (78, 85, 69, 90, 85)

# Perform the following operations:
# Determine the highest and lowest marks.
# Count the occurrences of the mark 85.
# Calculate the average marks using the sum() and len() functions.


# 1
print("maximum marks ",max(marks))
print("minimum marks ",min(marks))

# 2
# option 1
count = 0
for i in marks:
    if i == 85:
        count+=1
print(count)

# option 2
print(marks.count(85))

# 3
Avg=sum(marks)/len(marks)
print(Avg)

# Activity 4: Rainfall Data:

# The monthly_rainfall tuple provides the rainfall in millimeters for each month from January to December:

monthly_rainfall = (120, 150, 120, 180, 120, 90, 110, 130, 100, 140, 120, 160)

# Calculate the total annual rainfall.
# Determine the average monthly rainfall.
# Identify the month(s) with exactly 120 mm of rainfall. (Hint: Consider using enumerate() or .count().)
# Find the highest and lowest rainfall values recorded.
 
# 1
print(sum(monthly_rainfall))

# 2
Avg = sum(monthly_rainfall)/len(monthly_rainfall)
print(Avg)

# 3
month={
    1:'Jan',
    2:'Feb',
    3:'Mar',
    4:'Apr',
    5:'May',
    6:'June',
    7:'July',
    8:'Aug',
    9:'Sep',
    10:'oct',
    11:'Nov',
    12:'Dec'
}
new = []
for i,rain in enumerate(monthly_rainfall,1):
    if rain == 120:
        new.append(i)
for j in new:
    print(month[j])
print("Total months",monthly_rainfall.count(120))


# 4
print("maximum rainfall:",max(monthly_rainfall))
print("minimum rainfall:",min(monthly_rainfall))




