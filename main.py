import json #grab the json tool
with open("workouts.json") as file: #open workouts.json and call it file, closes aurtomatically after
        workouts = json.load(file) #read file and put data into the box workouts

for one_workout in workouts: #for each workout in the dictionary above print=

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

    print() #gap

    #print cardio after a gap
    for one_cardio in one_workout["cardio"]: #for=go thru each cardio set in the list one at a time 
        print(f"cardio - {one_cardio["activity type"]}: {one_cardio["minutes"]:g} min, incline: {one_cardio["incline"]:g}, speed: {one_cardio["speed"]:g}") #print cardio line

    print() #gap