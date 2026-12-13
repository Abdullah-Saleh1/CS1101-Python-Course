# Fitness Tracker
# weekly_steps = [8500, 11000, 9800, 10500, 7200, 12000, 9300]
# 1. display_summary
# -- Print Average 
# -- Print Each day weather goal met or not (goal = 10000)
# -- Day 1: 8500 steps - Goal is Met | Goal is Not Met
# -- Day2 ...............

# Define Local Varaibles & Global Variables
# Define Paramters & Arguments 

def calculate_average(steps_list):
  return sum(steps_list) / len(steps_list) 


def is_goal_met(steps, goal): 
  return steps >= goal

#                   Paramters
def display_summary(steps_list, goal = 10000):

  average = calculate_average(steps_list) # Arugment
  print(f"Weekly Average steps: {average:.2f}")

  day_number = 1

  for steps in steps_list: 

    if is_goal_met(steps, goal): 
      print(f"Day {day_number}: {steps} Goal is Met")
    else: 
      print(f"Day {day_number}:  {steps} Goal is Not Met")

    day_number += 1


weekly_steps = [8500, 11000, 9800, 10500, 7200, 12000, 9300] # global variables

display_summary(weekly_steps, 10000) # Arguments