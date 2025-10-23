
#This Lesson tought me data looping

attempts = [
    {"username": "admin", "success": False},
    {"username": "guest", "success": True},
    {"username": "root", "success": False}
]

for attempt in attempts:
    if attempt["success"]:
        print(f"{attempt['username']} logged in succesfully.")
    else:
        print(f"{attempt['username']} failed to log in.")