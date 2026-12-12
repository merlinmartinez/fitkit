# stores workout from nov 27
workout = {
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
} 

#print date and each set with a gap between exercises
print(workout["date"])
previous_exercise = ""
for one_set in workout["sets"]:
    if one_set["exercise"] != previous_exercise:
        print()
    if "note" in one_set:
        print(f"{one_set["exercise"]} - {one_set["set type"]}: {one_set["weight"]:g} lbs x {one_set["reps"]} ({one_set["note"]})")
    else:
        print(f"{one_set["exercise"]} - {one_set["set type"]}: {one_set["weight"]:g} lbs x {one_set["reps"]}")
    previous_exercise = one_set["exercise"]

print()

#print cardio after a gap
for one_cardio in workout["cardio"]:
    print(f"cardio - {one_cardio["activity type"]}: {one_cardio["minutes"]:g} min, incline: {one_cardio["incline"]:g}, speed: {one_cardio["speed"]:g}")
