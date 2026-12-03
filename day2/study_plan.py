goal_month = "January"
hours_per_day = 4
days_per_week = 6
weeks_in_the_plan = 10
hours_done = 15
total_hours = hours_per_day * days_per_week * weeks_in_the_plan
print("My plan:", total_hours, "hours by", goal_month)
print(type(total_hours))
hours_left = total_hours - hours_done
print("Hours left:", hours_left)

