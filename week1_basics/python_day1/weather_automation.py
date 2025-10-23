
#This program is to encorporate all lessons on loops and conditionals

day = 0
week = 7
days_of_the_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

temp_forcast = []

while day <= week-1:
    print(f"what is the temperture on {days_of_the_week[day]} ? ")
    temp = int(input())
    
    temp_forcast.append(temp)

    if temp < 60:
        print("It's freezing, wear a coat!")
    elif temp >= 60 and temp <= 80:
        print(f"Have a pleasent {days_of_the_week[day]}!")
    else:
        print(f"It's goint to be a hot {days_of_the_week[day]}, stay hydrated!")
    
    day = day+1

print("This Weeks Weather Report:")
day = 0

for forcast in days_of_the_week:
    print(f"{days_of_the_week[day]}: {temp_forcast[day]} degrees")
    day = day+1