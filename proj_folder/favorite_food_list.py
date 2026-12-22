# Lists and Dictionaries — Basic Level Exercises
# Five beginner-friendly exercises to practise working with Python lists and dictionaries.
# ---
# Exercise 1: Favourite Foods List
# Concepts: list creation, indexing, appending, removing
# Create a program that:
# Creates a list called `favourite_foods` containing at least 4 of your favourite foods as strings.
# Prints the first and last item in the list.
# Adds a new food to the end of the list using `.append()`.
# Removes the second item from the list using `.pop()` or `.remove()`.
# Prints the final list and its length.

favorite_food_list = ["cheese"]
grocery_list = []
drinks_list = []

party = {
    "favorite_food_list": favorite_food_list,
    "grocery_list": grocery_list,
    "drinks_list": drinks_list
}

print(party["favorite_food_list"])