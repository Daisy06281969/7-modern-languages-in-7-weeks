
#this is a precursor to week three working with JSON data files
# I will learn how to work with JSON files and the data stored within them

import json

#open JSON file and load its contents into variable

with open("attempts.json", "r") as file:
    attempts = json.load(file)

#loop through each dictionary in the list
for attempt in attempts:
        username = attempt["username"]
        success = attempt["success"]

        if success:
              print(f"{username} logged in successfully.")
        else:
              print(f"{username} failed to log in.")