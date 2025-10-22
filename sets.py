# rainfall_data = {120, 150, 180, 120, 90, 110, 130}
# # # (This set represents the rainfall in mm recorded across various districts this week.)
# # # How many rainfall values are in the set?
# # # Can you directly change the value of an item in a set? What output would you get when you try to change the value using its index ?
# # # Check if 150 is present inside rainfall_data. (hint: use in keyword and research)
# # # Convert the set to a list 
# # # Print every rainfall value by traversing through the set.
# # # Remove the value 120 from the above set.
# # # Add the value 110 to the above set and observe if any changes happen ? Why does 110 not appear twice ?


# # # 1
# print(len(rainfall_data))

# # # 2
# rainfall_data[0]= 190
# # # This error comes 'set' object does not support item assignment because sets are unordered,so did'nt change the values using index

# # # 3
# if 150 in rainfall_data:
#     print("present")
# else:
#     print("Not present")

# # # 4
# x=list(rainfall_data)
# print(x)

# # # 5
# for i in rainfall_data:
#     print(i)
# # # 6
# rainfall_data.remove(120)
# print(rainfall_data)

# # 7
# rainfall_data.add(110)
# print(rainfall_data)
# # sets does'nt allow duplicate elements only it allows unique

# activity 2
rainfall_chennai = {120, 140, 160, 180}
rainfall_madurai = {110, 130, 150, 180}
rainfall_coimbatore = {100, 120, 180, 200}
# The Rainfall data starts from Monday to Thursday here, if added more data, it will be considered as the next day in the week.

# Print all unique rainfall measurements for Chennai and Madurai.
# Merge all three readings into a new set using both the update() and union() methods.
# Common Rainfall: Identify rainfall values present in all three cities.
# Unique Chennai Rainfall: Determine unique rainfall values observed exclusively in Chennai.
# Rainfall in at least Two Cities: Find rainfall values recorded in a minimum of two cities.
# Create a new set where every rainfall value is increased by 10. 
# For e.g. if input is {120, 140, 160,180}, then output has to be {130, 150, 170, 190}	

# 1
total = rainfall_chennai.union(rainfall_madurai)
print(total)

# 2
merge = rainfall_chennai.union(rainfall_madurai,rainfall_coimbatore)
print(merge)

# 3
common = rainfall_chennai & rainfall_madurai & rainfall_coimbatore
print(common)

# 4
unique = rainfall_chennai - (rainfall_madurai.union(rainfall_coimbatore))
print(unique)

# 5
min_value = min(rainfall_madurai) , min(rainfall_chennai)
print(min_value)

# 6
increase = {x+10 for x in rainfall_chennai}
print(increase)

# 7
rainfall_coimbatore = {100, 120, 180, 200}
del rainfall_coimbatore

# 8
rainfall_chennai.clear()
print(rainfall_chennai)

