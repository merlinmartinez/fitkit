#tools 
import json #grab the json tool
from datetime import date #grab the date tool from the datetime toolbox

#load my saved workouts
with open("workouts.json") as file: #open workouts.json and call it file, closes automatically after
    workouts = json.load(file) #read file and put data into the box workouts

#load my saved exercise menu
with open("exercises.json") as file: #open exercises.json and call it file, closes automatically after
    exercises_list = json.load(file) #read file and put data into the box exercise names

#load my saved cardio menu
with open("cardios.json") as file: #open cardios.json and call it file, closes automatically after
    cardios_list = json.load(file) #read file and put data into the box for cardio_type

#set type menu
set_types = {"1": "warm up", "2": "working", "3": "heavier"} #menu that turns 1/2/3 into set type word

#recipe for printing one set
def print_set(one_set):
    if "note" in one_set: #if set has a note
        print(f"{one_set["exercise"]} - {one_set["set type"]}: {one_set["weight"]:g} lbs x {one_set["reps"]} ({one_set["note"]})") #print the set with its note
    else: #if set does not have a note
        print(f"{one_set["exercise"]} - {one_set["set type"]}: {one_set["weight"]:g} lbs x {one_set["reps"]}") #print without it  

#recipe for picking one workout
def pick_workout():
    for number, one_workout in enumerate(workouts, start=1): #for go thru each workout counting from 1
        print(number, one_workout["date"]) #show the number and that workouts date 
    history_search_date_num = input("choose date: ") #ask which date number, put answer in history_search_date_num
    if history_search_date_num.isdigit() and 1 <= int(history_search_date_num) <= len(workouts): #if its only digits and its on the date list
        position = int(history_search_date_num) - 1 #turn menu number into the list spot
        one_workout = workouts[position] #grab workout at that spot and put it in one_workout
        return one_workout #send the chosen day back
        
while True: #repeat forever (until break)
    #show the main menu
    print() #neat gap
    print("F I T K I T") #title
    print("-------------") #neat border
    print("(press ctrl-c at anytime to quit)") #teach user how to quit program
    print() #neat gap
    print("1 = log a workout") #choice menu 1
    print("2 = history") #choice menu 2
    print("3 = edit/delete workout") #choice menu 3
    print("4 = quit") #choice menu 4
    main_menu_input = input("choose: ") #waits for typing & puts answer in main_menu_input
    print() #neat gap

    if main_menu_input == "2": #if user input 2
        while True: #repeat history menu until 4   
            #print mini menu for choice 2
            print("1 = all workouts") #choice menu 1
            print("2 = one date") #choice menu 2
            print("3 = one exercise") #choice menu 3
            print("4 = back to main menu") #choice menu 4
            history_menu_input = input("choose: ") #waits for typing & puts answer in history_menu_input
            print() #neat gap

            if history_menu_input == "1": #if user input 1
                #print every workout like my gym log
                for one_workout in workouts: #for go thru each workout in the list and print it
                    #summary= print date and each set (with notes) with a gap between exercises
                    print(one_workout["date"]) #print workout date
                    previous_exercise = "" #create a variable , empty note to remember the last exercise
                    for one_set in one_workout["sets"]: #for=go thru the sets list one at a time 
                        if one_set["exercise"] != previous_exercise: #if singular set isnt the same exercise as the previous one
                            print() #separate with a gap
                        print_set(one_set) #use recipe to print this set
                        previous_exercise = one_set["exercise"] #rmm this sets exercise for the next set

                    print() #gap before cardio

                    #print cardio after a gap
                    for one_cardio in one_workout["cardio"]: #for=go thru each cardio set in the list one at a time 
                        print(f"cardio - {one_cardio["activity type"]}: {one_cardio["minutes"]:g} min, incline: {one_cardio["incline"]:g}, speed: {one_cardio["speed"]:g}") #print cardio line

                    print() #gap between days

            elif history_menu_input == "2": #if user input 2 (one date)
                one_workout = pick_workout()
                if one_workout is not None:
                    print(one_workout["date"]) #print workout date

                    previous_exercise = "" #create a variable , empty note to remember the last exercise
                    for one_set in one_workout["sets"]: #for=go thru the sets list one at a time 
                        if one_set["exercise"] != previous_exercise: #if singular set isnt the same exercise as the previous one
                            print() #separate with a gap
                        print_set(one_set) #use recipe to print this set
                        previous_exercise = one_set["exercise"] #rmm this sets exercise for the next set

                    print() #gap before cardio

                    #print cardio after a gap
                    for one_cardio in one_workout["cardio"]: #for=go thru each cardio set in the list one at a time 
                        print(f"cardio - {one_cardio["activity type"]}: {one_cardio["minutes"]:g} min, incline: {one_cardio["incline"]:g}, speed: {one_cardio["speed"]:g}") #print cardio line

                    print() #gap between days
                else: #otherwise (not on the date list)
                    print("             ^") #neater gap for invalid choice
                    print("not found, select number from list") #tell user their input isnt on the list
                    print() #gap before the main menu

            elif history_menu_input == "3": #if user input 3
                for number, exercise_name in enumerate(exercises_list, start=1): #go thru exercise list counting from 1
                    print(number, exercise_name) #show number and exercise name
                exercise_name_selection = input("choose exercise: ") #ask which exercise, put answer in exercise_name_selection
                if exercise_name_selection.isdigit() and 1 <= int(exercise_name_selection) <= len(exercises_list): #if its only digits and its on the workout list
                    position = int(exercise_name_selection) - 1 #turn exercise number into the list spot
                    exercise_name = exercises_list[position] #grab exercise at that spot and put it in exercise_name
                    for one_workout in workouts: #for=go thru each workout day
                        print() #print gap between days
                        print(one_workout["date"]) #print workout date
                        for one_set in one_workout["sets"]: #for=go thru the sets list one at a time
                            if exercise_name == one_set["exercise"]: #if this set is the exercise i picked
                                print_set(one_set)#use recipe to print this set
                    print() #gap

                else: #otherwise (bad answer)
                    print("                 ^") #neater gap for invalid choice
                    print("not found, select number from list") #tell user their input isnt on the list
                    print() #gap before history menu again
            elif history_menu_input == "4": #or else, if user input 4
                break #leave history, back to main menu
            else: #otherwise (bad answer)
                print("not found, select number from list") #tell user their input isnt on the list
                print() #gap before history menu again
                
    elif main_menu_input == "1": #or else, if user input 1 on main menu
        #ask for the date
        today = date.today().isoformat() #get todays date as text, put it in box "today"
        print() #blank line
        print ("(press ctrl-c at anytime to quit)") #tell user how to quit
        print() #blank line
        date_answer = input("date (press enter for today): ") #ask for date, put it in box "date_answer"
        if date_answer == "": #if nothing was typed & enter was pressed
            workout_date = today #use todays date
        else: #otherwise
            workout_date = date_answer #use date that was typed
        print(workout_date) #print workout date

        #ask for sets until Enter is pressed
        new_sets = [] #empty folder to collect the sets
        while True: #repeat forever (until break)
        #show the exercise menu
            for number, exercise_name in enumerate(exercises_list, start=1): #go thru the list counting from 1
                print(number, exercise_name) #show the number and exercise name
            print("0 = add new exercise") #show option to add new exercise
            #ask for exercise and check answer
            exercise = input("exercise (enter = done): ") #ask user for exercise
            if exercise == "": #if nothing was typed
                break #stop the loop 
            if exercise == "0": #if 0 was typed (add new)
                new_exercise = input("new exercise name: ") #ask for a new name
                exercise_name = new_exercise #use the new name for this set
                exercises_list.append(new_exercise) #add it to the exercise list
            else: #otherwise (a number was typed)
                if exercise.isdigit() and 1 <= int(exercise) <= len(exercises_list): #if its only digits and its on the menu
                    position = int(exercise) - 1 #turn the menu number into the list spot
                    exercise_name = exercises_list[position] #get exercise name at that spot
                else: #otherwise (bad answer)
                    print("          ^") #arrow pointing at bad answer
                    print("not found, pick from or add to list") #tell user what to do
                    print() #blank line before the menu
                    continue #skip the rest, go back to the top

            #ask for set type until its 1, 2, or 3
            set_type = input("set type (1=warmup 2=working 3=heavier): ") #ask for set type #, save in box "set_type"
            while set_type not in set_types: #repeat while the answer isnt in the menu
                set_type = input("not found, pick 1=warmup 2=working 3=heavier): ") #ask again showing the choices

            #ask for weight until its a number
            while True: #repeat until the weight is a number
                try: #try this (it might crash)
                    weight = float(input("weight: ")) #ask for weight, turn it into a decimal
                    break #it worked so stop asking
                except ValueError: #if it crashed with a bad number
                    print("not a number")  #tell user, then ask again

            #ask for reps until its a whole number
            while True: #repeat until the reps is a whole number
                try: #try this (it might crash)
                    reps = int(input("reps: ")) #ask for reps, turn it into an integer
                    break #it worked so stop asking
                except ValueError: #if it crashed with a bad number
                    print("not a whole number") #tell user, then ask again

            #pack the set (all inputs) and add it to todays sets
            new_set = {"exercise": exercise_name, "set type": set_types[set_type], "weight": weight, "reps": reps}  #put 4 answers into 1 set
            new_sets.append(new_set) #add this set to folder

        #ask for cardio until Enter is pressed
        new_cardios = [] #new list for cardio
        while True: #repeat forever (until break)
            #show the cardio menu
            for number, cardio_name in enumerate(cardios_list, start=1): #go thru the list counting from 1
                print(number, cardio_name) #show the number and cardio type name
            print("0 = add new cardio type") #show option to add new cardio
            #ask for cardio type and check answer
            cardio_input = input("cardio type (enter = done): ")#ask user for cardio
            if cardio_input == "": #if nothing was typed
                break #stop the loop:
            if cardio_input == "0": #if 0 was typed (add new)
                new_cardio_type = input("new cardio name: ") #ask for a new name
                cardio_name = new_cardio_type #put new name in cardio_name so it gets saved
                cardios_list.append(new_cardio_type) #add it to the cardio list
            else: #otherwise (a number was typed)
                if cardio_input.isdigit() and 1 <= int(cardio_input) <= len(cardios_list): #if its only digits and its on the menu
                    position = int(cardio_input) - 1 #turn the menu number into the list spot
                    cardio_name = cardios_list[position] #get cardio type at that spot
                else: #otherwise (bad answer)
                    print("          ^") #arrow pointing at bad answer
                    print("not found, pick from or add to list") #tell user what to do
                    print() #blank line before the menu
                    continue #skip the rest, go back to the top

            #ask for minutes, incline, and speed until theyre numbers
            while True: #repeat until minutes is a whole number
                try: #try this (it might crash)
                    minutes = int(input("minutes: ")) #ask for cardio duration, turn it into an integer
                    break #it worked so stop askng
                except ValueError: #if it crashed with a bad number
                    print("not a whole number") #tell user, then ask again

            while True: #repeat until incline is a dec
                try: #try this (it might crash)
                    incline = float(input("incline: ")) #ask for cardio incline, turn it into a dec
                    break #it worked so stop asking
                except ValueError: #if it crashed with a bad number
                    print("not a number") #tell user, then ask again

            while True: #repeat until speed is a dec
                try: #try this (it might crash)
                    speed = float(input("speed: ")) #ask for cardio speed, turn it into a dec
                    break #it worked so stop asking
                except ValueError: #if it crashed with a bad number
                    print("not a number") #tell user, then ask again

            #put the cardio answers together and add it to todays cardio
            new_cardio = {"activity type": cardio_name, "minutes": minutes, "incline": incline, "speed": speed } #put the 4 cardio answers into one cardio
            new_cardios.append(new_cardio) #add this cardio to the list of cardio i did for this workout

        #build the new workout and save it
        new_workout = {"date": workout_date, "sets": new_sets, "cardio": new_cardios} #the new page
        workouts.append(new_workout) #add to the end of the list
        #save all 3 files
        with open("workouts.json", "w") as file: #open file to write
            json.dump(workouts, file, indent=4) #write all workouts into it neatly
        with open("exercises.json", "w") as file: #open file to write
            json.dump(exercises_list, file, indent=4) #write all new exercise names into it neatly
        with open("cardios.json", "w") as file: #open file to write
            json.dump(cardios_list, file, indent=4) #write all cardio types into it neatly

    elif main_menu_input == "3": #or else, if user input 3 on main menu
        one_workout = pick_workout() #run pick_workout, put the day it gives back in one_workout
        if one_workout is not None: #if one_workout is not empty (a real day was picked)
            print("delete", one_workout["date"]) #show the word delete + that day's date
            delete_answer = input("are you sure? type y or n:  ") #ask sure?, put their answer in delete_answer
            if delete_answer == "y": #if their answer is y
                workouts.remove(one_workout) #take one_workout out of the workouts list
                with open("workouts.json", "w") as file: #open file to write
                    json.dump(workouts, file, indent=4) #write all workouts into it neatly
                print("deleted",one_workout["date"])  #show deleted + the date
            else: #otherwise (bad answer), if their answer was anything but y
                print("cancelled, nothing deleted") #tell user nothing was removed
                        
        else: #otherwise (bad answer)
            print("          ^") #arrow pointing at bad answer
            print("not found, select number from list") #tell user what to do
            print() #blank line before the menu

    elif main_menu_input == "4": #or else, if user input 4 on main menu
        break #stop completely
    else: #otherwise (bad answer)
        print("        ^") #neater gap for invalid choice
        print("not found, pick 1, 2, 3, 4") #tells user the error
        print () #gap