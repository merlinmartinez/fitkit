#tools
import json #grab the json tool
from datetime import date #grab the date tool from the datetime toolbox

#load my saved workouts
with open("workouts.json") as file: #open workouts.json and call it file, closes automatically after
    workouts = json.load(file) #read file and put data into the box workouts

#load my saved exercise menu
with open("exercises.json") as file: #open exercises.json and call it file, closes automatically after
    exercises_list = json.load(file) #read file and put data into the box exercise names

#print every workout like my gym log
for one_workout in workouts: #for go thru each workout in the list  and print it
    #summary= print date and each set (with notes) with a gap between exercises
    print(one_workout["date"]) #print workout date
    previous_exercise = "" #create a variable , empty note to remember the last exercise
    for one_set in one_workout["sets"]: #for=go thru the sets list one at a time 
        if one_set["exercise"] != previous_exercise: #if singular set isnt the same exercise as the previous one
            print() #separate with a gap
        if "note" in one_set: #if set has a note
            print(f"{one_set["exercise"]} - {one_set["set type"]}: {one_set["weight"]:g} lbs x {one_set["reps"]} ({one_set["note"]})") #print the set with its note
        else: #if set does not have a note
            print(f"{one_set["exercise"]} - {one_set["set type"]}: {one_set["weight"]:g} lbs x {one_set["reps"]}") #print without it
        previous_exercise = one_set["exercise"] #rmm this sets exercise for the next set

    print() #gap before cardio

    #print cardio after a gap
    for one_cardio in one_workout["cardio"]: #for=go thru each cardio set in the list one at a time 
        print(f"cardio - {one_cardio["activity type"]}: {one_cardio["minutes"]:g} min, incline: {one_cardio["incline"]:g}, speed: {one_cardio["speed"]:g}") #print cardio line

    print() #gap between days

#set type menu
set_types = {"1": "warm up", "2": "working", "3": "heavier"} #menu that turns 1/2/3 into set type word

#ask for the date
today = date.today().isoformat() #get todays date as text, put it in box "today"
print ("(press ctrl-c at anytime to quit)")
print()
date_answer = input("date (press enter for today): ") #ask for date, put it in box "answer"
if date_answer == "": #if nothing was typed & enter was pressed
    workout_date = today #use todays date
else: #otherwise
    workout_date = date_answer #use date that was typed
print(workout_date) #print workout date

#ask for sets until Enter is pressed
new_sets = [] #empty folder to collect the sets
while True: #repeat forever (until break)
    for number, exercise_name in enumerate(exercises_list, start=1):
        print(number, exercise_name)
    print("0 = add new exercise")
    exercise = input("exercise (enter = done): ") #ask user for exercise
    if exercise == "": #if nothing was typed
        break #stop the loop 
    if exercise == "0":
        new_exercise = input("new exercise name: ")
        exercise_name = new_exercise
        exercises_list.append(new_exercise)
    else: 
        if exercise.isdigit() and 1 <= int(exercise) <= len(exercises_list):
            position = int(exercise) - 1
            exercise_name = exercises_list[position]
        else:
            print("          ^")
            print("not found, pick from or add to list")
            print()
            continue

    set_type = input("set type (1=warmup 2=working 3=heavier): ") #ask for set type #, save in box "set_type"
    while set_type not in set_types:
        set_type = input("not found, pick 1=warmup 2=working 3=heavier): ")

    while True:
        try:
            weight = float(input("weight: "))
            break 
        except ValueError:
            print("not a number") 

    while True:
        try:
            reps = int(input("reps: "))
            break 
        except ValueError:
            print("not a whole number")
   
    new_set = {"exercise": exercise_name, "set type": set_types[set_type], "weight": weight, "reps": reps}  #put 4 answers into 1 set
    new_sets.append(new_set) #add this set to folder

#ask for cardio until Enter is pressed
new_cardios = [] #new list for cardio
while True: #repeat forever (until break)
    cardio_input = input("cardio type (enter = done): ")#ask user for cardio
    if cardio_input == "": #if nothing was typed
        break #stop the loop:
    minutes = float(input("minutes: ")) #ask for minutes, turn into a decimal
    incline = float(input("incline: ")) #ask for incline, turn into a decimal
    speed = float(input("speed: ")) #ask for speed, turn into a decimal
    new_cardio = {"activity type": cardio_input, "minutes": minutes, "incline": incline, "speed": speed } #put the 4 cardio answers into one cardio
    new_cardios.append(new_cardio) #add this cardio to folder

#build the new workout and save it
new_workout = {"date": workout_date, "sets": new_sets, "cardio": new_cardios} #the new page
workouts.append(new_workout) #add to the end of the list
with open("workouts.json", "w") as file: #open file to write
    json.dump(workouts, file, indent=4) #write all workouts into it neatly
with open("exercises.json", "w") as file: #open file to write
    json.dump(exercises_list, file, indent=4) #write all new workouts into it neatly