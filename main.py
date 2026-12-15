# stores workout from nov 27
workouts =[

        {
        "date": "2026-11-27",
        "sets": [
            {"exercise": "rdl", "set type": "warm up", "weight": 20.0, "reps": 15},
            {"exercise": "rdl", "set type": "working", "weight": 45.0, "reps": 7},
            {"exercise": "rdl", "set type": "heavier", "weight": 45.0, "reps": 10, "note": "grip slipping"},

            {"exercise": "goblet squat", "set type": "warm up", "weight": 25.0, "reps": 15},
            {"exercise": "goblet squat", "set type": "working", "weight": 55.0, "reps": 10},             
            {"exercise": "goblet squat", "set type": "heavier", "weight": 60.0, "reps": 6},

            {"exercise": "lunges", "set type": "warm up", "weight": 15.0, "reps": 15},
            {"exercise": "lunges", "set type": "working", "weight": 30.0, "reps": 10},             
            {"exercise": "lunges", "set type": "heavier", "weight": 35.0, "reps": 4},
            
            {"exercise": "hip adductor in", "set type": "warm up", "weight": 10.0, "reps": 15},
            {"exercise": "hip adductor in", "set type": "working", "weight": 20.0, "reps": 10},             
            {"exercise": "hip adductor in", "set type": "heavier", "weight": 20.0, "reps": 10},

            {"exercise": "hip abductor out", "set type": "warm up", "weight": 20.0, "reps": 15},
            {"exercise": "hip abductor out", "set type": "working", "weight": 40.0, "reps": 10},             
            {"exercise": "hip abductor out", "set type": "heavier", "weight": 50.0, "reps": 10, "note": "reduced range"},

            {"exercise": "hip thrust", "set type": "warm up", "weight": 65.0, "reps": 15},
            {"exercise": "hip thrust", "set type": "working", "weight": 135.0, "reps": 10},             
            {"exercise": "hip thrust", "set type": "heavier", "weight": 155.0, "reps": 6},
            {"exercise": "hip thrust", "set type": "heavier", "weight": 155.0, "reps": 7},
                ],
    "cardio": [
            {"activity type": "walk", "minutes": 20.0, "incline": 15.0, "speed": 2.5}
                ]
    },

    {
        "date": "2026-12-10",
        "sets": [
             {"exercise": "rdl", "set type": "warm up", "weight": 20.0, "reps": 15},
             {"exercise": "rdl", "set type": "working", "weight": 45.0, "reps": 8, "note": "grip gave out"},
             {"exercise": "rdl", "set type": "heavier", "weight": 50.0, "reps": 6},
 
             {"exercise": "barbell squat", "set type": "warm up", "weight": 45.0, "reps": 15},
             {"exercise": "barbell squat", "set type": "working", "weight": 95.0, "reps": 8},             
             {"exercise": "barbell squat", "set type": "heavier", "weight": 95.0, "reps": 8},

             {"exercise": "lunges", "set type": "warm up", "weight": 15.0, "reps": 15},
             {"exercise": "lunges", "set type": "working", "weight": 30.0, "reps": 12},             
             {"exercise": "lunges", "set type": "heavier", "weight": 35.0, "reps": 6},
             
             {"exercise": "hip adductor in", "set type": "warm up", "weight": 10.0, "reps": 15},
             {"exercise": "hip adductor in", "set type": "working", "weight": 20.0, "reps": 10},             
             {"exercise": "hip adductor in", "set type": "heavier", "weight": 30.0, "reps": 5},
 
             {"exercise": "hip abductor out", "set type": "warm up", "weight": 20.0, "reps": 15},
             {"exercise": "hip abductor out", "set type": "working", "weight": 50.0, "reps": 10},             
             {"exercise": "hip abductor out", "set type": "heavier", "weight": 55.0, "reps": 10},
 
             {"exercise": "hip thrust", "set type": "warm up", "weight": 90.0, "reps": 15},
             {"exercise": "hip thrust", "set type": "working", "weight": 185.0, "reps": 8},             
             {"exercise": "hip thrust", "set type": "heavier", "weight": 185.0, "reps": 5},
                 ],
     "cardio": []
    }
]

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

