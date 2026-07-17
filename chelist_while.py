# PART 1: Create today's list of chores
chores = ["Make your bed", "Feed the pet", "Take out the trash", "Wash the dishes"]

# PART 2: Store the original number of chores before starting
original_count = len(chores)

# PART 3: Print how many chores are on the list today
print("You have", original_count, "chores to finish today!")

# PART 4: Keep a counter for how many chores have been completed
completed_count = 0

# PART 5: Repeat while there are still chores left on the list
while len(chores) > 0:
    # PART 6: Show the next chore and ask if it has been completed
    next_chore = chores[0]
    answer = input("Have you finished: " + next_chore + "? (yes/no): ")

    # PART 7: Only remove the chore from the list once it is marked done
    if answer == "yes":
        chores.pop(0)
        completed_count = completed_count + 1
        print("Great job! Chore completed.")
    else:
        print("Okay, finish it and check again!")

    # PART 8: Print how many chores remain after each check
    print("Chores remaining:", len(chores))
    print("")

# PART 9: This only prints once the list is completely empty
print("===== ALL CHORES COMPLETE! =====")
print("Great work finishing your entire checklist today!")

# PART 10: A safe look at what an infinite loop would look like
print("")
print("Now let's safely peek at an infinite loop...")
test_value = 0
safety_counter = 0
while test_value <= 0:
    print("This condition never changes, so this would run forever!")
    safety_counter += 1
    if safety_counter == 3:
        print("(Stopping here on purpose - a real infinite loop never stops on its own!)")
        break

# PART 11: Print the final chore checklist summary
print("")
print("===== CHORE CHECKLIST SUMMARY =====")
print("Chores Assigned Today:", original_count)
print("Chores Completed:", completed_count)
print("Chores Remaining:", len(chores))
print("======================================")
