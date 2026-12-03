# stores workout from nov 27
workout = {
    "date": "2026-11-27",
    "sets": [
        {"exercise": "rdl", "set type": "warm up", "weight": 20.0, "reps": 15},
        {"exercise": "rdl", "set type": "working", "weight": 45.0, "reps": 7},
        {"exercise": "rdl", "set type": "heavier", "weight": 45.0, "reps": 10},

        {"exercise": "goblet squat", "set type": "warm up", "weight": 25.0, "reps": 15},
        {"exercise": "goblet squat", "set type": "working", "weight": 55.0, "reps": 10},             
        {"exercise": "goblet squat", "set type": "heavier", "weight": 60.0, "reps": 4}
    ]
}      
print(workout["date"])
for one_set in workout["sets"]:
    print(one_set["exercise"],one_set["set type"],one_set["weight"],"lbs x",one_set["reps"])

