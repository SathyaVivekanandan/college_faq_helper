
GOAL = 7

def free_hours(day):
    timetable = {
        "Mon": 1,
        "Tue": 0,
        "Wed": 2,
        "Thu": 1,
        "Fri": 0,
        "Sat": 3,
        "Sun": 2
    }
    return timetable[day]

plan = {}
remaining = GOAL

for day in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]:
    free = free_hours(day)
    use = min(free, remaining, 2)

    if use > 0:
        plan[day] = use

    remaining -= use
    print(
        f"{day}: free {free} h, planned {use} h, "
        f"still needed {remaining} h"
    )

if remaining == 0:
    print("Check: goal met")
else:
    print(f"Check: goal NOT met; {remaining} h remaining")

print("Plan:", plan)

approval = input("Save this plan? (yes/no): ").strip().lower()

if approval == "yes":
    with open("study_plan.txt", "w") as file:
        file.write(str(plan))
    print("Saved to study_plan.txt")
else:
    print("Cancelled. Plan was not saved.")
