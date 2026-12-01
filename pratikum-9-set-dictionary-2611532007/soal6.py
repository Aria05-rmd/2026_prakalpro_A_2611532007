schedule = {
  "Monday": ["Algorithms", "Calculus"],
  "Tuesday": ["English"],
  "Wednesday": ["Algorithms", "Physics", "Discrete Math"],	   
  "Thursday": ["Physics", "Calculus"],
  "Friday": ["Discrete Math"],
}

busiest_day = ""
count_course = 0
for day in schedule:
  if len(schedule[day]) > count_course:
    count_course = len(schedule[day])
    busiest_day = day
print(f"Busient Day : {busiest_day} ( {count_course} course )")

lesson = input("Nama MataKuliah: ").title()
count_day = 0

for day in schedule:
  if lesson in schedule[day]:
    count_day += 1
print(f"{lesson} : {count_day} days")