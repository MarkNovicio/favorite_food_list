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

tracker = add_list_item.ItemTracker()

party = {
    "favorite_food_list": tracker.items,
    "grocery_list": tracker.items,
    "drinks_list": drinks_list
}
list_to_update = int(input("Which list should I update? Press 1 for favorite_food_list, 2 for grocery_list, and 3 for drinks_list?:  "))

if list_to_update == 1:
    # tracker.update(party, list_to_update)
    user_input_favorite_food_item = input("Enter favorite food item (or press Enter to finish): ")

    while user_input_favorite_food_item:
        tracker.add_item(user_input_favorite_food_item)
        user_input_favorite_food_item = input("Enter favorite food item (or press Enter to finish): ")
    print(party["favorite_food_list"])

elif list_to_update == 2:
    # tracker.update(party, list_to_update)
    user_input_grocery_list_item = input("Enter grocery list (or press Enter to finish): ")

    while user_input_grocery_list_item:
        tracker.add_item(user_input_grocery_list_item)
        user_input_grocery_list_item = input("Enter grocery list (or press Enter to finish): ")
    print(party["grocery_list"])