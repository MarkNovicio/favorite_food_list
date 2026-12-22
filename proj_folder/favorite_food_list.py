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

import add_list_item

favorite_food_list = []
grocery_list = []
drinks_list = []

party = {
    "favorite_food_list": favorite_food_list,
    "grocery_list": grocery_list,
    "drinks_list": drinks_list
}
tracker = add_list_item.ItemTracker()

user_input_favorite_food_item = input("Enter favorite food item (or press Enter to finish): ")

while user_input_favorite_food_item:
    tracker.add_item(user_input_favorite_food_item)
    user_input_favorite_food_item = input("Enter favorite food item (or press Enter to finish): ")

print(party["favorite_food_list"])