
# Fitness Tracker – Custom Functions
def calculate_average(daily_steps):

  total = sum(daily_steps)
  average = total / len(daily_steps)
  return average

def is_goal_met(steps, goal=10000):
  return steps >= goal

# الدالة :3 طباعة ملخص األداء #
def display_summary(steps_list, goal=10000):

  avg = calculate_average(steps_list)
  print(f"Weekly Average Steps: {avg:.2f}")

  day_number = 1

  for steps in steps_list:
    if is_goal_met(steps): 
      status = "Goal Met"
    else: 
      status = "Goal Not Met"

    print(f"Day {day_number}: {steps} steps – {status}")
    day_number += 1

# استدعاء الدوال #
weekly_steps = [8500, 11000, 9800, 10500, 7200, 12000, 9300]
display_summary(weekly_steps)

# Fitness Tracker
# given a list [8500, 11000, 9800, 10500, 7200, 12000, 9300]
# 1. display_summary
# -- Print Average 
# -- Print Each day weather goal met or not (goal = 10000)
# -- Day 1: 10000 steps - Goal Met | Goal Not Met


