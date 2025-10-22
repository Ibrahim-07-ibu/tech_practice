# Part 2: Sets
# rainfall_data = {120, 150, 180, 120, 90, 110, 130}

# 1 How many rainfall values are in the set?

print("Number of rainfall values:", len(rainfall_data))

# 2 Can you directly change the value of an item in a set? What output would you get when you try to change the value using its index ?
no 
# 3 Check if 150 is present inside rainfall_data. (hint: use in keyword and research)

print("Is 150 present?", 150 in rainfall_data)

# 4 Convert the set to a list 

rainfall_list = list(rainfall_data)
print("Set converted to list:", rainfall_list)

# 5 Print every rainfall value by traversing through the set.

print("Traversing the set:")
for rain in rainfall_data:
    print(rain)

# 6 Remove the value 120 from the above set.

rainfall_data.remove(120)
print("After removing 120:", rainfall_data)

# 7 Add the value 110 to the above set and observe if any changes happen ? Why does 110 not appear twice ?

rainfall_data.add(110)

print("After adding 110 again:", rainfall_data)

# 110 does not appear twice because sets only store unique values.


# Joining Multiple Sets

rainfall_chennai = {120, 140, 160, 180}
rainfall_madurai = {110, 130, 150, 180}
rainfall_coimbatore = {100, 120, 180, 200}

# 1 Print all unique rainfall measurements for Chennai and Madurai.

unique_chennai_madurai = rainfall_chennai.union(rainfall_madurai)
print("Unique rainfall for Chennai & Madurai:", unique_chennai_madurai)

# 2 Merge all three readings into a new set using both the update() and union() methods.

all_rainfall_update = rainfall_chennai.copy()
all_rainfall_update.update(rainfall_madurai, rainfall_coimbatore)
print("All rainfall (update):", all_rainfall_update)

# 3 Common Rainfall: Identify rainfall values present in all three cities.

all_rainfall_union = rainfall_chennai.union(rainfall_madurai, rainfall_coimbatore)
print("All rainfall (union):", all_rainfall_union)

# 4 Unique Chennai Rainfall: Determine unique rainfall values observed exclusively in Chennai.

common_rainfall = rainfall_chennai.intersection(rainfall_madurai, rainfall_coimbatore)
print("Common rainfall in all three cities:", common_rainfall)

# 5 Rainfall in at least Two Cities: Find rainfall values recorded in a minimum of two cities.

unique_chennai = rainfall_chennai.difference(rainfall_madurai, rainfall_coimbatore)
print("Unique rainfall in Chennai:", unique_chennai)

# 6 Create a new set where every rainfall value is increased by 10. 

rainfall_chennai_plus10 = {x + 10 for x in rainfall_chennai}
print("Chennai rainfall increased by 10:", rainfall_chennai_plus10)
