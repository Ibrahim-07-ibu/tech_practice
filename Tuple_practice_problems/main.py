# Activity 1

fruits = ("apple", "banana", "cherry", "mango", "banana")

# 1 Determine the length of the fruits tuple.

length = len(fruits)
print(length)

# 2 Identify the index of the initial occurrence of "banana".

index_banana = fruits.index("banana")
print(index_banana)

# 3 Attempt to modify "cherry" to "grape" within the tuple. Explain the outcome and the reason behind it.

fruits[2] = "grape"

# reason : 'tuple can not be mdified cause it is immutable'

# 4 Transform the tuple into a list, make a modification, and then convert it back to a tuple

fruits_list = list(fruits)

fruits_list[2] = "grape"

fruits = tuple(fruits_list)

print(fruits)

# Activity 2

colors = ("red", "green", "blue")
shapes = ("circle", "square", "triangle")

# 1 Combine colors and shapes to create a new tuple called art.

art = colors + shapes
print(art)

# 2 Demonstrate how to repeat a tuple, specifically colors three times.

print(colors * 3)

# 3 Add an art element called “Diamond” to the art tuple.

art = art + ("Diamond",)

print(art)

# 4 Extract and print the middle element from the art tuple using slicing.

middle_index = len(art) // 2
middle = art[middle_index:middle_index+1]
print(middle)

# 5 Verify if the string "square" exists within the art tuple.

if "square" in art:
    print("Yes, 'square' is in the art tuple.")
else:
    print("No, 'square' is not in the art tuple.")

# Activity 3

marks = (78, 85, 69, 90, 85)

#  1 Determine the highest and lowest marks.


highest = max(marks)
lowest = min(marks)

print("Highest mark:", highest)
print("Lowest mark:", lowest)

# 2 Count the occurrences of the mark 85.

count = marks.count(85)
print("Number of times 85 appears:", count)

# 3 Calculate the average marks using the sum() and len() functions.

average = sum(marks) / len(marks)
print("Average mark:", average)

# Activity 4

monthly_rainfall = (120, 150, 120, 180, 120, 90, 110, 130, 100, 140, 120, 160)

# 1 Calculate the total annual rainfall.

total_rainfall = sum(monthly_rainfall)
print("Total annual rainfall:", total_rainfall, "mm")

# 2 Determine the average rainfall for the year.
average_rainfall = total_rainfall / len(monthly_rainfall)
print("Average monthly rainfall:", round(average_rainfall, 2), "mm")

#  3 Identify the month(s) with exactly 120 mm of rainfall. 
count_120 = monthly_rainfall.count(120)
print("Number of months with 120 mm rainfall:", count_120)

#  4 Find the highest and lowest rainfall values recorded.

highest = max(monthly_rainfall)
lowest = min(monthly_rainfall)
print("Highest rainfall:", highest, "mm")
print("Lowest rainfall:", lowest, "mm")